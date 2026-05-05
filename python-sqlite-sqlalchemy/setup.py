from setuptools import setup, find_packages

setup(
    name="project",
    version="1.0",
    packages=find_packages(),
    install_requires=[
        "pandas==1.0.3",
        "Flask==3.1.3",
        "SQLAlchemy==1.3.13",
        "Flask-SQLAlchemy==2.4.1",
        "Flask-Cors==6.0.0",
        "Flask-Bootstrap4==4.0.2",
        "Flask-WTF==0.14.3",
        "python-dateutil==2.8.1",
        "python-dotenv==1.2.2",
        "treelib",
    ],
)
