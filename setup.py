from setuptools import setup, find_packages

setup(
    name='mi_proyecto',
    version='0.1.0',
    packages=find_packages(where="src"),
    package_dir={"": "src"},
)
