# SPDX-FileCopyrightText: 2025 Helmholtz-Zentrum für Umweltforschung GmbH - UFZ
# SPDX-License-Identifier: GPL-3.0-or-later

import os
from setuptools import setup, find_packages

long_description = open('README.md', encoding='utf-8').read() if os.path.exists('README.md') else ''

setup(
    name='PyExpress',
    version='1.0',
    description='Python library for automating 3D image analysis pipelines',
    long_description = long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/Helmholtz-UFZ/PyExpress.git',
    author='Martin Kobe, Claudius Wehner, Rikard Graß',
    author_email='martin.kobe@ufz.de',
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Science/Research',
        'Operating System :: OS Independent',
        'Programming Language :: Python :: 3.11',
        'License :: OSI Approved :: GNU General Public License v3 or later (GPLv3+)',
    ],
    keywords='3D image analysis, photogrammetry, research, automation, pipeline',
    packages=find_packages(
        include=['PyExpress', 'PyExpress.*'],
        exclude=['LICENSES', 'DOCS']
    ),
    install_requires=[
        'influxdb-client==1.50.0',
        'pysftp==0.2.9',
        'opencv-python==4.13.0.92',
        'tifffile==2026.3.3',
        'pandas==3.0.3',
        'seaborn==0.13.2',
        'scikit-learn==1.9.0',
        'scikit-image==0.26.0',
        'minio==7.2.20',
        'numpy==2.4.6',
        'astral==3.2',
        'boto3==1.35.99',
        'jupyter==1.1.1',
        'notebook==7.5.7',
        'pyyaml==6.0.3',
        'requests==2.34.2'
    ],
    python_requires='>=3.9,<3.12',
    license_files=("LICENSE.md", "LICENSES/GPL-3.0-or-later.txt"),
    include_package_data=True,
    zip_safe=False,
)
