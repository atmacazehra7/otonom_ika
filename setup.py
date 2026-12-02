from setuptools import find_packages, setup

package_name = 'otonom_ika'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ogrenci',
    maintainer_email='ogrenci@todo.todo',
    description='Otonom IKA acil fren projesi',
    license='Apache-2.0',
    extras_require={'test': ['pytest']},
    entry_points={
        'console_scripts': [
            'lidar_run = otonom_ika.lidar:main',
            'fren_run = otonom_ika.fren:main',
        ],
    },
)
