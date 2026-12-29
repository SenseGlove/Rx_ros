from setuptools import setup
import os
from glob import glob

package_name = 'rx_ros'

setup(
    name=package_name,
    version='1.0.0',
    description='Rx interaction nodes',
    url='https://senseglove.com',
    author='Akshay Radhamohan Menon',
    author_email='akshay@senseglove.com',
    license='MIT',
    packages=[
        package_name,
        f'{package_name}.haptics',
        f'{package_name}.main',
    ],
    package_dir={'': '.'},
    package_data={f'{package_name}.haptics': ['tacto_generic.bin']},
    install_requires=[
        'setuptools',
        'Rx_API',
        'touchlab-comm-py',
    ],
    extras_require={
        'test': ['pytest'],
    },
    zip_safe=True,
    entry_points={
        'console_scripts': [
            # haptics
            'force_slider_node = rx_ros.haptics.force_slider:main',
            # main
            'rx_manager = rx_ros.main.rx_manager:main',
        ],
    },
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')),
    ],
)