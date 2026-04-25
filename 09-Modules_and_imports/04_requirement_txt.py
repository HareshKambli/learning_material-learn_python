"""
requirement.txt file is used to save all installed packages and their version

requirement.txt look like this:

numpy==1.24.0
pandas==2.0.0
requests==2.28.2

"""

# save all installed package of your project to file
"pip freeze > requirements.txt"


# another team member want same project setup then share this requirement.txt file
# and ask him to run below command
" pip install -r requirements.txt"


#This is how you share your project's dependencies with teammates
