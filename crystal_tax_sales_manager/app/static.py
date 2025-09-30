from fastapi.staticfiles import StaticFiles


def mount_static(app):
    app.mount("/public", StaticFiles(directory="/workspace/crystal_tax_sales_manager/public"), name="public")
