from setuptools import find_packages, setup

package_name = 'my_s_package'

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
    maintainer='mcea',
    maintainer_email='tkdnjsrl2@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'my_s_node = my_s_package.my_s_node:main',
            'tutle_sub_pub = my_s_package.tutle_sub_pub:main',
        ],
    },
)
