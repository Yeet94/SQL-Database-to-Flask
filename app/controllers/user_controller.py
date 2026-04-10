from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from services.user_service import UserService

user_service = UserService()

user_controller = Blueprint('user', __name__)

# Route to render the authentication page
@user_controller.route('/auth', methods=['GET'])
def auth_page():
    return render_template('auth.html')

# New route for handling user registration
@user_controller.route('/register', methods=['POST'])
def register():
    # Retrieve username and password from the form
    username = request.form['username']
    password = request.form['password']
    # Try to register the user using the provided username and password
    user = user_service.register(username, password)
    # If successful, add successful flash message and redirect to auth page
    if user:
        flash("Registration successful! Please log in.")
        return redirect(url_for('user.auth_page'))
    # If it fails, add failure flash message and redirect to auth page
    else:
        flash("User already exists.")
        return redirect(url_for('user.auth_page'))
    
@user_controller.route('/login', methods=['POST'])
def login():
    # Retrieve username and password from the registration form
    username = request.form['username']
    password = request.form['password']
    # Try to login the user using the provided username and password
    user = user_service.login(username, password)
    # # If successful, add user.id to session and redirect to the list page
    if user:
        session['user_id'] = user.id
        return redirect(url_for('todo.list_todos'))
    # If it fails, add failure flash message and redirect to auth page
    else:
        flash("Invalid username or password.")
        return redirect(url_for('user.auth_page'))


@user_controller.route('/logout', methods=['POST'])
def logout():
    # Remove 'user_id' from session to log out the user
    session.pop('user_id', None)
    flash("User logged out")

    # Redirect the user to the authentication page after logging out
    return redirect(url_for('user.auth_page'))
