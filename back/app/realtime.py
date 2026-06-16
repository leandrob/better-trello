from app import socketio


def notify_board_changed(board_id):
    socketio.emit('board-changed', {}, namespace=f'/boardss/{board_id}')

def notify_user(user_id):
    socketio.emit('users-board-changed', {}, namespace=f'/usersz/{user_id}')
