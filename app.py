import os
import json
import markdown
from flask import Flask, render_template, request, abort, redirect, url_for, make_response
from models import db, DocArticle, BlogPost, ApiReference, ReleaseNote, SearchIndex
from env_support import env_bp

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///chrome_dev.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'dev-mock-secret'

db.init_app(app)
app.register_blueprint(env_bp)

md = markdown.Markdown(extensions=['fenced_code', 'tables', 'toc', 'codehilite'])


def render_md(text):
    md.reset()
    return md.convert(text) if text else ''


@app.context_processor
def inject_globals():
    theme = request.cookies.get('theme', 'light')
    return dict(theme=theme, render_md=render_md)


# --- Sidebar structure ---
SIDEBAR = {
    'extensions': [
        {'title': 'Getting Started', 'items': [
            {'title': 'Welcome', 'slug': 'extensions/get-started'},
            {'title': 'Development basics', 'slug': 'extensions/get-started/development-basics'},
            {'title': 'Your first extension', 'slug': 'extensions/get-started/first-extension'},
        ]},
        {'title': 'Core Concepts', 'items': [
            {'title': 'Manifest V3 overview', 'slug': 'extensions/mv3-overview'},
            {'title': 'Architecture overview', 'slug': 'extensions/architecture-overview'},
            {'title': 'Content scripts', 'slug': 'extensions/content-scripts'},
            {'title': 'Service workers', 'slug': 'extensions/service-workers'},
            {'title': 'Messaging', 'slug': 'extensions/messaging'},
            {'title': 'Permissions', 'slug': 'extensions/permissions'},
        ]},
        {'title': 'API Reference', 'items': [
            {'title': 'API reference', 'slug': 'extensions/reference/api'},
        ]},
    ],
    'devtools': [
        {'title': 'Overview', 'items': [
            {'title': 'DevTools overview', 'slug': 'devtools/overview'},
        ]},
        {'title': 'Panels', 'items': [
            {'title': 'Elements panel', 'slug': 'devtools/elements'},
            {'title': 'Console', 'slug': 'devtools/console'},
            {'title': 'Network panel', 'slug': 'devtools/network'},
            {'title': 'Performance panel', 'slug': 'devtools/performance'},
            {'title': 'Sources panel', 'slug': 'devtools/sources'},
        ]},
    ],
    'webstore': [
        {'title': 'Publishing', 'items': [
            {'title': 'Publishing guide', 'slug': 'webstore/publish'},
            {'title': 'Best practices', 'slug': 'webstore/best-practices'},
        ]},
    ],
    'web-platform': [
        {'title': 'Features', 'items': [
            {'title': 'Web Platform overview', 'slug': 'web-platform/overview'},
            {'title': 'WebGPU', 'slug': 'web-platform/webgpu'},
            {'title': 'View Transitions', 'slug': 'web-platform/view-transitions'},
        ]},
    ],
    'privacy-sandbox': [
        {'title': 'Overview', 'items': [
            {'title': 'Privacy Sandbox overview', 'slug': 'privacy-sandbox/overview'},
            {'title': 'Topics API', 'slug': 'privacy-sandbox/topics'},
            {'title': 'Attribution Reporting', 'slug': 'privacy-sandbox/attribution-reporting'},
            {'title': 'CHIPS', 'slug': 'privacy-sandbox/chips'},
            {'title': 'Fenced Frames', 'slug': 'privacy-sandbox/fenced-frames'},
        ]},
    ],
}

DOC_CATEGORIES = [
    {'key': 'extensions', 'title': 'Extensions', 'icon': 'extension', 'desc': 'Extend and customize the Chrome browsing experience.'},
    {'key': 'devtools', 'title': 'DevTools', 'icon': 'build', 'desc': 'Debug, profile, and optimize your web applications.'},
    {'key': 'webstore', 'title': 'Chrome Web Store', 'icon': 'store', 'desc': 'Publish and distribute your extensions.'},
    {'key': 'web-platform', 'title': 'Web Platform', 'icon': 'language', 'desc': 'Explore the latest web platform capabilities.'},
    {'key': 'privacy-sandbox', 'title': 'Privacy Sandbox', 'icon': 'security', 'desc': 'Privacy-preserving APIs for the web.'},
]


def get_sidebar_for_category(category):
    return SIDEBAR.get(category, [])


def detect_category(slug):
    for cat in SIDEBAR:
        if slug.startswith(cat):
            return cat
    return 'extensions'


# --- Routes ---

@app.route('/')
def index():
    recent_posts = BlogPost.query.order_by(BlogPost.published_at.desc()).limit(3).all()
    return render_template('index.html', recent_posts=recent_posts, categories=DOC_CATEGORIES)


@app.route('/docs')
@app.route('/docs/')
def docs_index():
    return render_template('docs/index.html', categories=DOC_CATEGORIES)


@app.route('/docs/<path:slug>')
def docs_article(slug):
    # Check for special routes
    if slug == 'extensions' or slug == 'extensions/':
        articles = DocArticle.query.filter_by(category='extensions').order_by(DocArticle.order).all()
        return render_template('extensions/index.html',
                               articles=articles,
                               sidebar=get_sidebar_for_category('extensions'))

    if slug == 'extensions/reference/api' or slug == 'extensions/reference/api/':
        apis = ApiReference.query.order_by(ApiReference.namespace).all()
        return render_template('extensions/api_list.html', apis=apis,
                               sidebar=get_sidebar_for_category('extensions'))

    if slug.startswith('extensions/reference/api/'):
        api_name = slug.replace('extensions/reference/api/', '')
        api = ApiReference.query.filter(
            (ApiReference.name == api_name) |
            (ApiReference.namespace == 'chrome.' + api_name)
        ).first()
        if not api:
            abort(404)
        return render_template('extensions/api_detail.html', api=api,
                               sidebar=get_sidebar_for_category('extensions'))

    # Generic doc article
    article = DocArticle.query.filter_by(slug=slug).first()
    if not article:
        abort(404)
    category = detect_category(slug)
    sidebar = get_sidebar_for_category(category)
    breadcrumbs = build_breadcrumbs(slug, article.title)
    return render_template('docs/article.html', article=article,
                           sidebar=sidebar, breadcrumbs=breadcrumbs,
                           category=category)


@app.route('/blog')
@app.route('/blog/')
def blog_index():
    page = request.args.get('page', 1, type=int)
    tag = request.args.get('tag', '')
    per_page = 10
    query = BlogPost.query.order_by(BlogPost.published_at.desc())
    if tag:
        query = query.filter(BlogPost.tags.contains(tag))
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    all_tags = set()
    for post in BlogPost.query.all():
        for t in post.tag_list:
            all_tags.add(t)
    return render_template('blog/index.html', posts=pagination.items,
                           pagination=pagination, current_tag=tag,
                           all_tags=sorted(all_tags))


@app.route('/blog/<slug>')
def blog_post(slug):
    post = BlogPost.query.filter_by(slug=slug).first()
    if not post:
        abort(404)
    related = BlogPost.query.filter(BlogPost.id != post.id).order_by(
        BlogPost.published_at.desc()).limit(3).all()
    return render_template('blog/post.html', post=post, related=related)


@app.route('/release-notes')
@app.route('/release-notes/')
def release_notes():
    notes = ReleaseNote.query.order_by(ReleaseNote.version.desc()).all()
    return render_template('release_notes/index.html', notes=notes)


@app.route('/search')
def search():
    q = request.args.get('q', '').strip()
    page = request.args.get('page', 1, type=int)
    per_page = 10
    results = []
    total = 0
    if q:
        query = SearchIndex.query.filter(
            (SearchIndex.title.ilike(f'%{q}%')) |
            (SearchIndex.snippet.ilike(f'%{q}%')) |
            (SearchIndex.keywords.ilike(f'%{q}%'))
        )
        total = query.count()
        results = query.offset((page - 1) * per_page).limit(per_page).all()
    return render_template('search_results.html', query=q, results=results,
                           total=total, page=page, per_page=per_page)


@app.route('/toggle-theme', methods=['POST'])
def toggle_theme():
    current = request.cookies.get('theme', 'light')
    new_theme = 'dark' if current == 'light' else 'light'
    referer = request.headers.get('Referer', '/')
    resp = make_response(redirect(referer))
    resp.set_cookie('theme', new_theme, max_age=365*24*3600)
    return resp


def build_breadcrumbs(slug, title):
    parts = slug.split('/')
    crumbs = [{'title': 'Docs', 'url': '/docs'}]
    path = ''
    for i, part in enumerate(parts[:-1]):
        path += part + '/'
        nice = part.replace('-', ' ').title()
        crumbs.append({'title': nice, 'url': f'/docs/{path.rstrip("/")}'})
    crumbs.append({'title': title, 'url': None})
    return crumbs


@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404


def init_db():
    with app.app_context():
        db.create_all()
        if DocArticle.query.count() == 0:
            from seed_data import seed_all
            seed_all(db)
            print("Database seeded successfully.")


if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)
