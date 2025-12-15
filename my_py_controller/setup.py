from setuptools import find_packages, setup

package_name = 'my_py_controller'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='azmi',
    maintainer_email='azmioztas580@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'baslat_yayin = my_py_controller.simple_publisher:main',
            'dinle_yayin = my_py_controller.simple_subscriber:main',
        ],
    },
)
