import os
from pathlib import Path

import click
from flask import Flask

from app.extensions import csrf, db, login_manager


def create_app(test_config=None):
    app = Flask(
        __name__,
        instance_relative_config=True,
        instance_path=(
            "/tmp/ifcm-cuida-instance" if os.environ.get("VERCEL") else None
        ),
    )
    instance_dir = Path(app.instance_path)
    default_upload_dir = (
        Path("/tmp/ifcm-cuida-uploads")
        if os.environ.get("VERCEL")
        else Path(app.root_path) / "static" / "uploads"
    )
    database_url = os.environ.get("DATABASE_URL")
    if database_url:
        if database_url.startswith("postgres://"):
            database_url = database_url.replace("postgres://", "postgresql://", 1)
        if database_url.startswith("postgresql://"):
            database_url = database_url.replace(
                "postgresql://", "postgresql+psycopg://", 1
            )

    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY", "dev-only-change-this-secret-key"),
        SQLALCHEMY_DATABASE_URI=database_url
        or f"sqlite:///{(instance_dir / 'ifcm.db').as_posix()}",
        SQLALCHEMY_ENGINE_OPTIONS=(
            {"connect_args": {"prepare_threshold": None}}
            if database_url and database_url.startswith("postgresql+psycopg://")
            else {}
        ),
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        UPLOAD_FOLDER=os.environ.get("UPLOAD_FOLDER", str(default_upload_dir)),
        MAX_CONTENT_LENGTH=5 * 1024 * 1024,
        SUPABASE_URL=os.environ.get("SUPABASE_URL"),
        SUPABASE_SERVICE_ROLE_KEY=os.environ.get("SUPABASE_SERVICE_ROLE_KEY"),
        SUPABASE_STORAGE_BUCKET=os.environ.get(
            "SUPABASE_STORAGE_BUCKET", "ifcm-cuida-fotos"
        ),
    )
    if test_config:
        app.config.update(test_config)

    os.makedirs(app.instance_path, exist_ok=True)
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    supabase_url = app.config.get("SUPABASE_URL")
    if supabase_url:
        # Aceita tanto a URL-base do projeto quanto a URL da Data API.
        # O cliente Supabase precisa receber apenas a origem do projeto.
        supabase_url = supabase_url.rstrip("/")
        if supabase_url.endswith("/rest/v1"):
            supabase_url = supabase_url[:-len("/rest/v1")]
        app.config["SUPABASE_URL"] = supabase_url

    supabase_key = app.config.get("SUPABASE_SERVICE_ROLE_KEY")
    if bool(supabase_url) != bool(supabase_key):
        raise RuntimeError(
            "Configure SUPABASE_URL e SUPABASE_SERVICE_ROLE_KEY juntas."
        )
    if supabase_url and supabase_key:
        from supabase import create_client

        app.extensions["supabase_storage"] = create_client(
            supabase_url, supabase_key
        )
    elif os.environ.get("VERCEL"):
        raise RuntimeError(
            "Configure SUPABASE_URL e SUPABASE_SERVICE_ROLE_KEY na Vercel."
        )

    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    from app import models  # noqa: F401
    from app.admin import admin_bp
    from app.auth import auth_bp
    from app.reports import reports_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(reports_bp)
    app.register_blueprint(admin_bp)

    with app.app_context():
        db.create_all()

        # Garante categorias iniciais também no banco recém-criado da nuvem.
        # A operação é idempotente e não cria contas de demonstração.
        from app.models import Category

        if not Category.query.first():
            starter_categories = [
                ("Elétrica", "Lâmpadas, tomadas e instalações elétricas."),
                ("Hidráulica", "Vazamentos, torneiras e instalações hidráulicas."),
                ("Estrutura", "Portas, janelas, fechaduras, salas e áreas comuns."),
                ("Equipamentos", "Computadores, ventiladores e outros equipamentos."),
                ("Limpeza e conservação", "Banheiros, pátios e conservação dos espaços."),
            ]
            db.session.add_all(
                Category(name=name, description=description)
                for name, description in starter_categories
            )
            db.session.commit()

    @app.cli.command("seed-demo")
    def seed_demo():
        """Create local demonstration accounts and starter categories."""
        from app.models import Category, User

        if not User.query.filter_by(email="admin@ifcm.edu.br").first():
            admin = User(name="Gestor IFCM", email="admin@ifcm.edu.br", role="admin")
            admin.set_password("Admin123!")
            db.session.add(admin)
        if not User.query.filter_by(email="aluno@ifcm.edu.br").first():
            student = User(name="Estudante de demonstração", email="aluno@ifcm.edu.br", role="aluno")
            student.set_password("Aluno123!")
            db.session.add(student)

        starter_categories = [
            ("Elétrica", "Lâmpadas, tomadas e instalações elétricas."),
            ("Hidráulica", "Vazamentos, torneiras e instalações hidráulicas."),
            ("Estrutura", "Portas, janelas, fechaduras, salas e áreas comuns."),
            ("Equipamentos", "Computadores, ventiladores e outros equipamentos."),
            ("Limpeza e conservação", "Banheiros, pátios e conservação dos espaços."),
        ]
        for name, description in starter_categories:
            if not Category.query.filter_by(name=name).first():
                db.session.add(Category(name=name, description=description))

        db.session.commit()
        click.echo("Dados de demonstração criados (ou já existentes).")

    @app.cli.command("init-db")
    def init_db():
        """Create database tables."""
        db.create_all()
        click.echo("Banco de dados inicializado.")

    return app
