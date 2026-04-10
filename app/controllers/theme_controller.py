from flask import Blueprint, redirect, url_for, session

theme_controller = Blueprint('theme', __name__)

@theme_controller.route('/set_theme/<string:theme>', methods=['GET'])
def set_theme(theme):
    # Store the theme preference in the session
    session['theme'] = theme
    # Redirect back to the ToDo list to apply the new theme
    return redirect(url_for('todo.list_todos'))