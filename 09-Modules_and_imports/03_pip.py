"""
pip is Python package manager
Using pip you can download and install third party libraries from the internet (pypi.org)
pip is like an app store

"""

"   pip commands    "
#you have to run in console

"------ Installing package ---------"

#install latest version
"pip install request"

#install specific version
"pip install request==2.28.0"

#install minimum version
"pip install request>=2.25.0"

#install multiple package at once
"pip install numpy pandas matplotlib"

#upgrade existing package
"pip install --upgrade requests"

#install from requirements file
"pip install -r requirements.txt"


#---------------------------------------------------------------

" ---------------- Viewing installed package ----------------- "

#list all installed package
"pip list"

#show details of one package
"pip show requests"

#check outdated package
"pip list --outdated"


#---------------------------------------------------------------

" ---------------- Removing package ----------------- "
# Uninstall a package
"pip uninstall requests"

# Uninstall without confirmation prompt
"pip uninstall requests -y"