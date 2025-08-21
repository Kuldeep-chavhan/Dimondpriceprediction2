from setuptools import setup,find_packages # type: ignore
from typing import List

def get_requirements(file_path:str)->list[str]:
    requirements=[]
    with open(file_path) as file_obj:
        requirements=file_obj.readlines()
        requirements= [req.replace("\n","")for req in requirements]

        return requirements


setup(
  name= 'Dimondpriceprediction',
  version='0.0.1',
  author='kuldeep',
  author_email='kuldeepchavhan2018@gmail.com',
  install_requires=get_requirements('requirements.txt'),
  packages=find_packages()


)