from importlib.metadata import version, PackageNotFoundError

pacotes = [
    "jupyterlab",
    "numpy",
    "scikit-learn",
    "folium",
    "geopy",
    "fastapi",
    "mkdocs",
    "mkdocstrings-python",
    "mkdocs-material",
    "sqlalchemy",
    "psycopg2-binary",
    "jupysql",
    "pandas",
    "mlflow",
    "boto3",
    "pyarrow",
    "plotly",
    "ipykernel",
    "python-dotenv",
    "torch",
    "pytorch",
    "faiss-cpu",
]

for pacote in pacotes:
    try:
        print(f"[OK] {pacote}: {version(pacote)}")
    except PackageNotFoundError:
        print(f"[FALTA] {pacote}")