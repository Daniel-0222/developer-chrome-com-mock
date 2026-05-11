from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class DocArticle(db.Model):
    __tablename__ = 'doc_articles'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    slug = db.Column(db.String(255), unique=True, nullable=False)
    content = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(100), nullable=False)
    subcategory = db.Column(db.String(100), nullable=True)
    order = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f'<DocArticle {self.title}>'


class BlogPost(db.Model):
    __tablename__ = 'blog_posts'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    slug = db.Column(db.String(255), unique=True, nullable=False)
    content = db.Column(db.Text, nullable=False)
    summary = db.Column(db.String(500), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    tags = db.Column(db.String(500), nullable=True)
    published_at = db.Column(db.DateTime, nullable=False)
    hero_image_url = db.Column(db.String(500), nullable=True)

    def __repr__(self):
        return f'<BlogPost {self.title}>'

    @property
    def tag_list(self):
        if self.tags:
            return [t.strip() for t in self.tags.split(',')]
        return []


class ApiReference(db.Model):
    __tablename__ = 'api_references'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    namespace = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text, nullable=False)
    methods = db.Column(db.JSON, nullable=True)
    events = db.Column(db.JSON, nullable=True)
    types = db.Column(db.JSON, nullable=True)
    permissions = db.Column(db.JSON, nullable=True)
    availability = db.Column(db.String(100), default='Stable')

    def __repr__(self):
        return f'<ApiReference {self.namespace}>'


class ReleaseNote(db.Model):
    __tablename__ = 'release_notes'

    id = db.Column(db.Integer, primary_key=True)
    version = db.Column(db.Integer, nullable=False)
    channel = db.Column(db.String(20), nullable=False)
    date = db.Column(db.DateTime, nullable=False)
    highlights = db.Column(db.JSON, nullable=False)
    blog_url = db.Column(db.String(500), nullable=True)

    def __repr__(self):
        return f'<ReleaseNote Chrome {self.version}>'


class SearchIndex(db.Model):
    __tablename__ = 'search_index'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    url = db.Column(db.String(500), nullable=False)
    snippet = db.Column(db.String(500), nullable=False)
    content_type = db.Column(db.String(20), nullable=False)
    keywords = db.Column(db.String(500), nullable=True)

    def __repr__(self):
        return f'<SearchIndex {self.title}>'
