from Cython.Build import cythonize
from setuptools import Extension, setup

extra_compile_args = ["-O2"]
extra_link_args = []
extensions = [
    Extension(
        "folder_hash",
        sources=["folder_hash.pyx"],
        extra_compile_args=extra_compile_args,
        extra_link_args=extra_link_args,
    )
]
setup(
    name="folder_hash",
    version="1.4.7",
    description="Fast folder hashing C extension",
    ext_modules=cythonize(
        extensions,
        compiler_directives={
            "language_level": "3",
            "boundscheck": False,
            "wraparound": False,
            "initializedcheck": False,
            "nonecheck": False,
        },
    ),
    zip_safe=False,
)
