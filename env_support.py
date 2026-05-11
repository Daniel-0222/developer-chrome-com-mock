from flask import Blueprint, jsonify, request
from models import db, DocArticle, BlogPost, ApiReference, ReleaseNote

env_bp = Blueprint('env_support', __name__, url_prefix='/env')


@env_bp.route('/health')
def health():
    return jsonify({'status': 'ok'})


@env_bp.route('/state')
def state():
    return jsonify({
        'docs': DocArticle.query.count(),
        'blog_posts': BlogPost.query.count(),
        'api_references': ApiReference.query.count(),
        'release_notes': ReleaseNote.query.count(),
    })


@env_bp.route('/reset', methods=['GET', 'POST'])
def reset():
    from seed_data import seed_all
    db.drop_all()
    db.create_all()
    seed_all(db)
    return jsonify({'status': 'reset_complete'})


@env_bp.route('/blog/create', methods=['POST'])
def create_blog():
    data = request.json
    post = BlogPost(
        title=data['title'],
        slug=data.get('slug', data['title'].lower().replace(' ', '-')),
        content=data.get('content', ''),
        summary=data.get('summary', ''),
        author=data.get('author', 'Chrome Team'),
        tags=data.get('tags', ''),
    )
    db.session.add(post)
    db.session.commit()
    return jsonify({'id': post.id, 'slug': post.slug})


@env_bp.route('/doc/create', methods=['POST'])
def create_doc():
    data = request.json
    doc = DocArticle(
        title=data['title'],
        slug=data.get('slug', data['title'].lower().replace(' ', '-')),
        content=data.get('content', ''),
        category=data.get('category', 'general'),
        subcategory=data.get('subcategory', ''),
    )
    db.session.add(doc)
    db.session.commit()
    return jsonify({'id': doc.id, 'slug': doc.slug})
