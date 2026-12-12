from pathlib import Path
from uuid import uuid4

from flask import Blueprint, abort, current_app, flash, redirect, render_template, request, send_from_directory, url_for
from flask_login import current_user, login_required
from werkzeug.utils import secure_filename

from app.extensions import db
from app.forms import ReportForm
from app.models import Category, Report, ReportHistory

reports_bp = Blueprint("reports", __name__)
STATUSES = ("Aberto", "Em análise", "Em andamento", "Resolvido", "Arquivado")
ALLOWED_IMAGE_EXTENSIONS = {"jpg", "jpeg", "png", "gif", "webp"}
IMAGE_CONTENT_TYPES = {
    "jpg": "image/jpeg",
    "jpeg": "image/jpeg",
    "png": "image/png",
    "gif": "image/gif",
    "webp": "image/webp",
}


@reports_bp.get("/")
def home():
    return redirect(url_for("reports.list_reports") if current_user.is_authenticated else url_for("auth.login"))


@reports_bp.get("/uploads/<path:filename>")
@login_required
def uploaded_file(filename):
    storage_client = current_app.extensions.get("supabase_storage")
    if storage_client:
        try:
            result = storage_client.storage.from_(
                current_app.config["SUPABASE_STORAGE_BUCKET"]
            ).create_signed_url(filename, 3600)
            signed_url = (
                result.get("signedURL")
                or result.get("signedUrl")
                or result.get("signed_url")
            )
            if not signed_url:
                current_app.logger.error("Supabase Storage não retornou URL assinada.")
                abort(404)

            # A API do Supabase pode retornar um caminho relativo
            # (por exemplo, /object/sign/bucket/arquivo). Nesse caso,
            # precisamos convertê-lo em uma URL absoluta do projeto.
            if signed_url.startswith("/"):
                supabase_url = current_app.config["SUPABASE_URL"].rstrip("/")
                if signed_url.startswith("/storage/v1/"):
                    signed_url = f"{supabase_url}{signed_url}"
                else:
                    signed_url = f"{supabase_url}/storage/v1{signed_url}"

            return redirect(signed_url)
        except Exception:
            current_app.logger.exception("Não foi possível gerar URL para a imagem.")
            abort(404)

    return send_from_directory(current_app.config["UPLOAD_FOLDER"], filename)


@reports_bp.route("/solicitacoes", methods=["GET", "POST"])
@login_required
def list_reports():
    query = Report.query.join(Category)
    # Solicitações arquivadas ficam visíveis somente para gestores.
    if not current_user.is_admin:
        query = query.filter(Report.status != "Arquivado")

    category_id = request.args.get("categoria", type=int)
    status = request.args.get("status", "")
    location = request.args.get("local", "").strip()
    if category_id:
        query = query.filter(Report.category_id == category_id)
    if status in STATUSES:
        query = query.filter(Report.status == status)
    if location:
        query = query.filter(Report.location.ilike(f"%{location}%"))

    reports = query.order_by(Report.created_at.desc()).all()
    categories = Category.query.filter_by(active=True).order_by(Category.name).all()
    return render_template(
        "reports/list.html",
        reports=reports,
        categories=categories,
        selected_category=category_id,
        selected_status=status if status in STATUSES else "",
        selected_location=location,
        statuses=STATUSES if current_user.is_admin else tuple(
            item for item in STATUSES if item != "Arquivado"
        ),
    )


@reports_bp.route("/solicitacoes/nova", methods=["GET", "POST"])
@login_required
def create_report():
    form = ReportForm()
    categories = Category.query.filter_by(active=True).order_by(Category.name).all()
    form.category_id.choices = [(category.id, category.name) for category in categories]
    if not categories:
        flash("Ainda não há categorias disponíveis. Peça a um gestor para cadastrar uma.", "warning")
        return redirect(url_for("reports.list_reports"))

    if form.validate_on_submit():
        category = db.session.get(Category, form.category_id.data)
        if category is None or not category.active:
            form.category_id.errors.append("Selecione uma categoria ativa.")
            return render_template("reports/new.html", form=form)

        image_filename = None
        image = form.image.data
        if image and image.filename:
            original_name = secure_filename(image.filename)
            extension = Path(original_name).suffix.lower().lstrip(".")
            if extension not in ALLOWED_IMAGE_EXTENSIONS:
                form.image.errors.append("Envie uma imagem JPG, PNG, GIF ou WEBP.")
                return render_template("reports/new.html", form=form)

            image_filename = f"{uuid4().hex}.{extension}"
            storage_client = current_app.extensions.get("supabase_storage")
            try:
                if storage_client:
                    image_bytes = image.read()
                    storage_client.storage.from_(
                        current_app.config["SUPABASE_STORAGE_BUCKET"]
                    ).upload(
                        image_filename,
                        image_bytes,
                        file_options={
                            "content-type": IMAGE_CONTENT_TYPES[extension],
                            "upsert": "false",
                        },
                    )
                else:
                    image.save(
                        Path(current_app.config["UPLOAD_FOLDER"]) / image_filename
                    )
            except Exception:
                current_app.logger.exception("Falha ao salvar imagem da solicitação.")
                form.image.errors.append(
                    "Não foi possível salvar a imagem. Tente novamente."
                )
                return render_template("reports/new.html", form=form)

        report = Report(
            title=form.title.data.strip(),
            description=form.description.data.strip(),
            location=form.location.data.strip(),
            category=category,
            author=current_user,
            image_filename=image_filename,
        )
        report.history.append(
            ReportHistory(actor=current_user, status="Aberto", note="Solicitação registrada.")
        )
        db.session.add(report)
        db.session.commit()
        flash("Problema registrado com sucesso.", "success")
        return redirect(url_for("reports.report_detail", report_id=report.id))

    if "Not a valid choice." in form.category_id.errors:
        form.category_id.errors = ["Selecione uma categoria ativa."]
    return render_template("reports/new.html", form=form)


@reports_bp.get("/solicitacoes/<int:report_id>")
@login_required
def report_detail(report_id):
    report = db.session.get(Report, report_id)
    if report is None:
        abort(404)
    # Impede que usuários comuns acessem solicitações arquivadas pelo link direto.
    if report.status == "Arquivado" and not current_user.is_admin:
        abort(404)
    update_form = None
    if current_user.is_admin:
        from app.forms import ReportUpdateForm

        update_form = ReportUpdateForm(status=report.status, priority=report.priority)
    return render_template("reports/detail.html", report=report, update_form=update_form)


@reports_bp.post("/solicitacoes/<int:report_id>/atualizar")
@login_required
def update_report(report_id):
    if not current_user.is_admin:
        abort(403)
    report = db.session.get(Report, report_id)
    if report is None:
        abort(404)

    from app.forms import ReportUpdateForm

    form = ReportUpdateForm()
    if form.validate_on_submit():
        changed = report.status != form.status.data or report.priority != form.priority.data
        report.status = form.status.data
        report.priority = form.priority.data
        note = form.note.data.strip() if form.note.data else ""
        if changed or note:
            report.history.append(
                ReportHistory(actor=current_user, status=report.status, note=note)
            )
        db.session.commit()
        flash("Solicitação atualizada.", "success")
    else:
        flash("Não foi possível atualizar. Confira os campos informados.", "danger")
    return redirect(url_for("reports.report_detail", report_id=report.id))
