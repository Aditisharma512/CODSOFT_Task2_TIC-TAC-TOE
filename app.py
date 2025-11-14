# app.py
from flask import Flask, render_template, request, jsonify
from tic_tac_toe import best_move, check_winner, check_draw, AI, HUMAN

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/move', methods=['POST'])
def move():
    data = request.get_json()
    board = data['board']
    print("Current board:", board)

    if check_winner(board) or check_draw(board):
        return jsonify({'board': board, 'winner': check_winner(board)})

    move_index = best_move(board)
    board[move_index] = AI
    winner = check_winner(board)
    draw = check_draw(board)

    return jsonify({
        'board': board,
        'winner': winner,
        'draw': draw
    })

if __name__ == '__main__':
    app.run(debug=True)
