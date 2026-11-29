from setuptools import find_packages, setup

package_name = 'nubot_nav'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/config', ['config/nubot.rviz']),
        ('share/' + package_name + '/launch', ['launch/explore.launch.xml']),
        ('share/' + package_name + '/launch', ['launch/manual_explore.launch.xml']),
        ('share/' + package_name + '/config', ['config/nav2_params.yaml']),
    ],
    package_data={'': ['py.typed']},
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Karissa Barbu',
    maintainer_email='karissabarbu2027@u.northwestern.edu',
    description='Creates a simulated robot to map and navigate an environment',
    license='GPLv3',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'explore = nubot_nav.explore:main',
        ],
    },
)
