import tkinter as tk
import random
import json
from tkinter import messagebox, filedialog

# Tetromino shapes
SHAPES = {
    'I': [[1, 1, 1, 1]],
    'O': [[1, 1], [1, 1]],
    'T': [[0, 1, 0], [1, 1, 1]],
    'S': [[0, 1, 1], [1, 1, 0]],
    'Z': [[1, 1, 0], [0, 1, 1]],
    'J': [[1, 0, 0], [1, 1, 1]],
    'L': [[0, 0, 1], [1, 1, 1]],
}

# Color schemes
COLOR_SCHEMES = {
    'Classic': {
        'I': '#00f0f0',
        'O': '#f0f000',
        'T': '#a000f0',
        'S': '#00f000',
        'Z': '#f00000',
        'J': '#0000f0',
        'L': '#f0a000',
        '_': '#f000a0',
        '.': '#00a0f0',
        '0': '#a0f000',
        '=': '#f0a0f0',
        'H': '#f06000',
        'empty': '#000000',
        'grid': '#333333'
    },
    'Calculator': {
        'I': '#212416',
        'O': '#212416',
        'T': '#212416',
        'S': '#212416',
        'Z': '#212416',
        'J': '#212416',
        'L': '#212416',
        '_': '#212416',
        '.': '#212416',
        '0': '#212416',
        '=': '#212416',
        'H': '#212416',
        'empty': '#9ba890',
        'grid': '#8a9880'
    },
    'GameBoy': {
        'I': '#3C412C',
        'O': '#3C412C',
        'T': '#3C412C',
        'S': '#3C412C',
        'Z': '#3C412C',
        'J': '#3C412C',
        'L': '#3C412C',
        '_': '#3C412C',
        '.': '#3C412C',
        '0': '#3C412C',
        '=': '#3C412C',
        'H': '#3C412C',
        'empty': '#A8C64E',
        'grid': '#A8C64E'
    },
    'NES': {
        'I': '#00d8f8',
        'O': '#f8d800',
        'T': '#a800f8',
        'S': '#00f800',
        'Z': '#f83800',
        'J': '#0058f8',
        'L': '#f87800',
        '_': '#f800d8',
        '.': '#00a8f8',
        '0': '#a8f800',
        '=': '#d800f8',
        'H': '#f8a800',
        'empty': '#000000',
        'grid': '#404040'
    },
    'Pastel': {
        'I': '#b4e7f5',
        'O': '#fff4b4',
        'T': '#e7b4f5',
        'S': '#b4f5c8',
        'Z': '#f5b4c8',
        'J': '#b4c8f5',
        'L': '#f5d2b4',
        '_': '#f5b4e7',
        '.': '#b4f5f0',
        '0': '#dcf5b4',
        '=': '#d2b4f5',
        'H': '#f5c8b4',
        'empty': '#1a1a2e',
        'grid': '#2a2a3e'
    },
    'Black and White': {
        'I': '#000000',
        'O': '#000000',
        'T': '#000000',
        'S': '#000000',
        'Z': '#000000',
        'J': '#000000',
        'L': '#000000',
        '_': '#000000',
        '.': '#000000',
        '0': '#000000',
        '=': '#000000',
        'H': '#000000',
        'empty': '#ffffff',
        'grid': '#cccccc'
    },
    'Greyscale': {
        'I': '#ffffff',
        'O': '#cccccc',
        'T': '#999999',
        'S': '#888888',
        'Z': '#777777',
        'J': '#666666',
        'L': '#555555',
        '_': '#eeeeee',
        '.': '#dddddd',
        '0': '#bbbbbb',
        '=': '#aaaaaa',
        'H': '#444444',
        'empty': '#000000',
        'grid': '#222222'
    },
    'Neon': {
        'I': '#00ffff',
        'O': '#ffff00',
        'T': '#ff00ff',
        'S': '#39ff14',
        'Z': '#ff073a',
        'J': '#00d9ff',
        'L': '#ff6600',
        '_': '#ff0099',
        '.': '#0066ff',
        '0': '#99ff00',
        '=': '#cc00ff',
        'H': '#ff9900',
        'empty': '#000000',
        'grid': '#0a0a0a'
    },
    'Muted': {
        'I': '#8b4513',
        'O': '#cd853f',
        'T': '#daa520',
        'S': '#bc8f8f',
        'Z': '#cd5c5c',
        'J': '#4682b4',
        'L': '#d2691e',
        '_': '#a0522d',
        '.': '#8fbc8f',
        '0': '#b8860b',
        '=': '#9370db',
        'H': '#e9967a',
        'empty': '#2f1b0c',
        'grid': '#3f2b1c'
    },
    'Yellow': {
        'I': '#ffff00',
        'O': '#ffff00',
        'T': '#ffff00',
        'S': '#ffff00',
        'Z': '#ffff00',
        'J': '#ffff00',
        'L': '#ffff00',
        '_': '#ffff00',
        '.': '#ffff00',
        '0': '#ffff00',
        '=': '#ffff00',
        'H': '#ffff00',
        'empty': '#000000',
        'grid': '#ff00ff'
    },
    'Summer Day': {
        'I': '#5A9CB5',
        'O': '#FACE68',
        'T': '#FAAC68',
        'S': '#5A9CB5',
        'Z': '#FACE68',
        'J': '#FA6868',
        'L': '#5A9CB5',
        '_': '#5A9CB5',
        '.': '#FA6868',
        '0': '#FADC68',
        '=': '#7AB5C5',
        'H': '#FA8868',
        'empty': '#F5F5DC',
        'grid': '#D5D5BC'
    },
    'Ocean': {
        'I': '#1e90ff',
        'O': '#4682b4',
        'T': '#6495ed',
        'S': '#00ced1',
        'Z': '#20b2aa',
        'J': '#5f9ea0',
        'L': '#48d1cc',
        '_': '#87ceeb',
        '.': '#4169e1',
        '0': '#00bfff',
        '=': '#7b68ee',
        'H': '#40e0d0',
        'empty': '#001a33',
        'grid': '#003366'
    },
    'Candy': {
        'I': '#ff69b4',
        'O': '#ffd700',
        'T': '#da70d6',
        'S': '#98fb98',
        'Z': '#ff6347',
        'J': '#87ceeb',
        'L': '#ffa500',
        '_': '#ff1493',
        '.': '#9370db',
        '0': '#ffb6c1',
        '=': '#dda0dd',
        'H': '#ff8c69',
        'empty': '#2d1b2e',
        'grid': '#3d2b3e'
    }
}

COLORS = COLOR_SCHEMES['Classic'].copy()

class Tetris:
    def __init__(self, root):
        self.root = root
        self.root.title("✦ ULTIMATRIS ✦")
        
        # Game constants
        self.COLS = 10
        self.ROWS = 20
        self.CELL_SIZE = 30
        
        # Game state
        self.board = [[None for _ in range(self.COLS)] for _ in range(self.ROWS)]
        self.score = 0
        self.level = 1
        self.lines_cleared = 0
        self.game_over = False
        self.paused = False
        self.editor_mode = False
        
        # Current piece state
        self.current_piece = None
        self.current_shape = None
        self.current_color = None
        self.current_x = 0
        self.current_y = 0
        
        # Hold/swap piece
        self.held_piece = None
        self.can_swap = True
        
        # Preview queue
        self.preview_queue = []
        self.bag = []
        
        # Current color scheme
        self.current_scheme = 'Classic'
        
        # Editor drag state
        self.editor_dragging = False
        self.editor_paint_mode = None
        self.editor_active_canvas = None
        
        # Easter egg trackers
        self.secret_unlocked = False
        self.rainbow_mode = False
        self.gravity_flip = False
        self.mario_mode = False
        
        # Animation state
        self.tetris_animation_active = False
        self.tetris_animation_frame = 0
        
        # Undo/redo state
        self.undo_stack = []
        self.redo_stack = []
        
        # Setup UI
        self.setup_ui()
        
        # Initialize game
        self.new_game()
        
    def setup_ui(self):
        # Menu bar
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # Game menu
        game_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Game", menu=game_menu)
        game_menu.add_command(label="New Game", command=self.new_game, accelerator="Ctrl+N")
        game_menu.add_command(label="Pause/Resume", command=self.toggle_pause, accelerator="P")
        game_menu.add_separator()
        game_menu.add_command(label="Undo", command=self.undo_move, accelerator="Ctrl+Z")
        game_menu.add_command(label="Redo", command=self.redo_move, accelerator="Ctrl+Shift+Z")
        game_menu.add_separator()
        game_menu.add_command(label="Save Game", command=self.save_game, accelerator="Ctrl+S")
        game_menu.add_command(label="Load Game", command=self.load_game, accelerator="Ctrl+O")
        game_menu.add_separator()
        game_menu.add_command(label="Exit", command=self.root.quit)
        
        # Editor menu
        editor_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Editor", menu=editor_menu)
        editor_menu.add_command(label="Toggle Editor Mode", command=self.toggle_editor, accelerator="E")
        editor_menu.add_command(label="Clear Board", command=self.clear_board)
        
        # Color scheme menu
        color_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Themes", menu=color_menu)
        
        self.scheme_var = tk.StringVar(value=self.current_scheme)
        for scheme_name in COLOR_SCHEMES.keys():
            color_menu.add_radiobutton(label=scheme_name, variable=self.scheme_var, 
                                      value=scheme_name, command=lambda s=scheme_name: self.change_color_scheme(s))
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="Controls", command=self.show_controls)
        help_menu.add_command(label="About", command=self.show_about)
        
        # Keyboard shortcuts
        self.root.bind('<Control-n>', lambda e: self.new_game())
        self.root.bind('<Control-s>', lambda e: self.save_game())
        self.root.bind('<Control-o>', lambda e: self.load_game())
        self.root.bind('<Control-z>', lambda e: self.undo_move())
        self.root.bind('<Control-Shift-Z>', lambda e: self.redo_move())
        self.root.bind('e', lambda e: self.toggle_editor())
        self.root.bind('E', lambda e: self.toggle_editor())
        
        # Main frame
        main_frame = tk.Frame(self.root, bg='#1a1a1a')
        main_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # Configure grid weights for expansion
        main_frame.grid_rowconfigure(0, weight=1)
        main_frame.grid_columnconfigure(0, weight=0)
        main_frame.grid_columnconfigure(1, weight=1)
        main_frame.grid_columnconfigure(2, weight=0)
        
        # Left panel (hold box)
        left_panel = tk.Frame(main_frame, bg='#1a1a1a')
        left_panel.grid(row=0, column=0, padx=5)
        
        tk.Label(left_panel, text="HOLD (H)", bg='#1a1a1a', fg='white', font=('Arial', 10, 'bold')).pack()
        self.hold_canvas = tk.Canvas(left_panel, width=120, height=120, bg='#000000', highlightthickness=1, highlightbackground='#666666')
        self.hold_canvas.pack(pady=5)
        
        # Editor instructions for hold
        self.hold_editor_label = tk.Label(left_panel, text="", bg='#1a1a1a', fg='#00ff00', font=('Arial', 8))
        self.hold_editor_label.pack()
        
        # Center panel (game board)
        center_panel = tk.Frame(main_frame, bg='#1a1a1a')
        center_panel.grid(row=0, column=1, padx=5)
        
        self.canvas = tk.Canvas(center_panel, width=self.COLS * self.CELL_SIZE, 
                                height=self.ROWS * self.CELL_SIZE, bg='#000000',
                                highlightthickness=2, highlightbackground='#666666')
        self.canvas.pack()
        
        # Right panel (preview and info)
        right_panel = tk.Frame(main_frame, bg='#1a1a1a')
        right_panel.grid(row=0, column=2, padx=5)
        
        tk.Label(right_panel, text="NEXT", bg='#1a1a1a', fg='white', font=('Arial', 10, 'bold')).pack()
        self.preview_canvas = tk.Canvas(right_panel, width=120, height=360, bg='#000000', highlightthickness=1, highlightbackground='#666666')
        self.preview_canvas.pack(pady=5)
        
        # Editor instructions for preview
        self.preview_editor_label = tk.Label(right_panel, text="", bg='#1a1a1a', fg='#00ff00', font=('Arial', 8))
        self.preview_editor_label.pack()
        
        # Score panel
        score_frame = tk.Frame(right_panel, bg='#1a1a1a')
        score_frame.pack(pady=10)
        
        self.score_label = tk.Label(score_frame, text="Score: 0", bg='#1a1a1a', fg='white', font=('Arial', 12, 'bold'))
        self.score_label.pack()
        
        self.level_label = tk.Label(score_frame, text="Level: 1", bg='#1a1a1a', fg='white', font=('Arial', 12, 'bold'))
        self.level_label.pack()
        
        self.lines_label = tk.Label(score_frame, text="Lines: 0", bg='#1a1a1a', fg='white', font=('Arial', 12, 'bold'))
        self.lines_label.pack()
        
        # Key bindings for game controls
        self.root.bind('<Left>', lambda e: self.move(-1, 0))
        self.root.bind('<Right>', lambda e: self.move(1, 0))
        self.root.bind('<Down>', lambda e: self.move(0, 1))
        self.root.bind('<Up>', lambda e: self.rotate())
        self.root.bind('<space>', lambda e: self.hard_drop())
        self.root.bind('h', lambda e: self.swap_hold())
        self.root.bind('H', lambda e: self.swap_hold())
        self.root.bind('p', lambda e: self.toggle_pause())
        self.root.bind('P', lambda e: self.toggle_pause())
        
        # Easter egg mode bindings - now directly accessible!
        self.root.bind('r', lambda e: self.toggle_rainbow_mode())
        self.root.bind('R', lambda e: self.toggle_rainbow_mode())
        self.root.bind('g', lambda e: self.toggle_gravity_flip())
        self.root.bind('G', lambda e: self.toggle_gravity_flip())
        self.root.bind('m', lambda e: self.toggle_mario_mode())
        self.root.bind('M', lambda e: self.toggle_mario_mode())
        self.root.bind("w", lambda e: self.toggle_wrong_mode())
        self.root.bind("W", lambda e: self.toggle_wrong_mode())
        
        # Editor mode bindings
        self.canvas.bind('<Button-1>', self.editor_click)
        self.canvas.bind('<B1-Motion>', self.editor_drag)
        self.canvas.bind('<ButtonRelease-1>', self.editor_release)
        
        # Hold canvas editor bindings
        self.hold_canvas.bind('<Button-1>', self.editor_hold_click)
        
        # Preview canvas editor bindings
        self.preview_canvas.bind('<Button-1>', self.editor_preview_click)
        
    def new_game(self):
        self.board = [[None for _ in range(self.COLS)] for _ in range(self.ROWS)]
        self.score = 0
        self.level = 1
        self.lines_cleared = 0
        self.game_over = False
        self.paused = False
        self.editor_mode = False
        self.held_piece = None
        self.can_swap = True
        self.preview_queue = []
        self.bag = []
        self.undo_stack = []
        self.redo_stack = []
        
        self.fill_preview_queue()
        self.spawn_piece()
        self.update_display()
        self.game_loop()
        
    def fill_preview_queue(self):
        while len(self.preview_queue) < 3:
            if not self.bag:
                self.bag = list(SHAPES.keys())
                random.shuffle(self.bag)
            self.preview_queue.append(self.bag.pop())
    
    def spawn_piece(self):
        self.fill_preview_queue()
        self.current_shape = self.preview_queue.pop(0)
        self.fill_preview_queue()
        
        self.current_piece = [row[:] for row in SHAPES[self.current_shape]]
        
        # Rainbow mode: randomize color
        if self.rainbow_mode:
            colors = ['#ff0000', '#ff7f00', '#ffff00', '#00ff00', '#0000ff', '#4b0082', '#9400d3']
            self.current_color = random.choice(colors)
        else:
            self.current_color = COLORS[self.current_shape]
        
        self.current_x = self.COLS // 2 - len(self.current_piece[0]) // 2
        
        # Gravity flip easter egg - spawn from bottom
        if self.gravity_flip:
            # Find the lowest position where piece can be placed
            self.current_y = self.ROWS - 1
            while self.current_y > 0 and self.check_collision(self.current_piece, self.current_x, self.current_y):
                self.current_y -= 1
        else:
            self.current_y = 0
        
        self.can_swap = True
        
        if self.check_collision(self.current_piece, self.current_x, self.current_y):
            self.game_over = True
            messagebox.showinfo("Game Over", f"Game Over! Final Score: {self.score}")
    
    def check_collision(self, piece, x, y):
        for row_idx, row in enumerate(piece):
            for col_idx, cell in enumerate(row):
                if cell:
                    board_x = x + col_idx
                    board_y = y + row_idx
                    if (board_x < 0 or board_x >= self.COLS or 
                        board_y >= self.ROWS or
                        (board_y >= 0 and self.board[board_y][board_x] is not None)):
                        return True
        return False
    
    def move(self, dx, dy):
        if self.game_over or self.paused or self.editor_mode:
            return
        
        new_x = self.current_x + dx
        new_y = self.current_y + dy
        
        # Reverse direction in gravity flip mode
        if self.gravity_flip:
            new_y = self.current_y - dy  # Move up instead of down
        
        if not self.check_collision(self.current_piece, new_x, new_y):
            self.current_x = new_x
            self.current_y = new_y
            self.update_display()
            return True
        elif (dy > 0 and not self.gravity_flip) or (dy > 0 and self.gravity_flip):
            # Lock piece when it can't move further
            self.lock_piece()
        return False
    
    def rotate(self):
        if self.game_over or self.paused or self.editor_mode:
            return
        
        # Rotate 90 degrees clockwise
        rotated = [[self.current_piece[len(self.current_piece) - 1 - j][i] 
                   for j in range(len(self.current_piece))] 
                   for i in range(len(self.current_piece[0]))]
        
        # Try rotation with wall kicks
        if not self.check_collision(rotated, self.current_x, self.current_y):
            self.current_piece = rotated
        elif not self.check_collision(rotated, self.current_x - 1, self.current_y):
            self.current_piece = rotated
            self.current_x -= 1
        elif not self.check_collision(rotated, self.current_x + 1, self.current_y):
            self.current_piece = rotated
            self.current_x += 1
        
        self.update_display()
    
    def hard_drop(self):
        if self.game_over or self.paused or self.editor_mode:
            return
        
        while self.move(0, 1):
            self.score += 2
        self.update_display()
    
    def lock_piece(self):
        # Save state for undo before locking
        self.save_state_for_undo()
        
        for row_idx, row in enumerate(self.current_piece):
            for col_idx, cell in enumerate(row):
                if cell:
                    board_y = self.current_y + row_idx
                    board_x = self.current_x + col_idx
                    if 0 <= board_y < self.ROWS:
                        self.board[board_y][board_x] = self.current_color
        
        self.clear_lines()
        self.spawn_piece()
        self.update_display()
    
    def clear_lines(self):
        lines_to_clear = []
        for row_idx in range(self.ROWS):
            if all(cell is not None for cell in self.board[row_idx]):
                lines_to_clear.append(row_idx)
        
        if lines_to_clear:
            # Easter egg: Check for Tetris (4 lines at once)
            if len(lines_to_clear) == 4:
                if not self.secret_unlocked:
                    messagebox.showinfo("🎉 TETRIS!", 
                                      "Amazing! You cleared 4 lines at once!\n\n" +
                                      "Secret modes unlocked!\n\n" +
                                      "Press R = Rainbow Mode 🌈\n" +
                                      "Press G = Gravity Flip 🔄\n" +
                                      "Press M = Mario Mode 🍄")
                    self.secret_unlocked = True
                # Start Tetris animation
                self.tetris_animation_active = True
                self.tetris_animation_frame = 0
                self.animate_tetris()
            
            # Clear lines from bottom to top
            for row_idx in sorted(lines_to_clear, reverse=True):
                del self.board[row_idx]
            
            # Add new empty lines at the top
            for _ in range(len(lines_to_clear)):
                self.board.insert(0, [None for _ in range(self.COLS)])
            
            lines = len(lines_to_clear)
            self.lines_cleared += lines
            self.score += [0, 100, 300, 500, 800][min(lines, 4)] * self.level
            self.level = 1 + self.lines_cleared // 10
    
    def swap_hold(self):
        if self.game_over or self.paused or self.editor_mode or not self.can_swap:
            return
        
        if self.held_piece is None:
            self.held_piece = self.current_shape
            self.spawn_piece()
        else:
            self.held_piece, self.current_shape = self.current_shape, self.held_piece
            self.current_piece = [row[:] for row in SHAPES[self.current_shape]]
            self.current_color = COLORS[self.current_shape]
            self.current_x = self.COLS // 2 - len(self.current_piece[0]) // 2
            self.current_y = 0
        
        self.can_swap = False
        self.update_display()
    
    def toggle_pause(self):
        if not self.game_over and not self.editor_mode:
            self.paused = not self.paused
            if not self.paused:
                self.game_loop()
    
    def toggle_editor(self):
        self.editor_mode = not self.editor_mode
        if self.editor_mode:
            self.paused = True
            self.hold_editor_label.config(text="Click to cycle")
            self.preview_editor_label.config(text="Click to cycle")
            messagebox.showinfo("Editor Mode", 
                              "Click & drag on board to paint/erase blocks.\n" +
                              "Click HOLD or NEXT areas to change pieces.\n" +
                              "Use Editor menu or press 'E' to exit.")
        else:
            self.paused = False
            self.hold_editor_label.config(text="")
            self.preview_editor_label.config(text="")
            self.game_loop()
        self.update_display()
    
    def clear_board(self):
        if messagebox.askyesno("Clear Board", "Are you sure you want to clear the entire board?"):
            self.board = [[None for _ in range(self.COLS)] for _ in range(self.ROWS)]
            self.update_display()
    
    def save_state_for_undo(self):
        """Save current game state for undo functionality"""
        state = {
            'board': [row[:] for row in self.board],  # Deep copy
            'score': self.score,
            'level': self.level,
            'lines_cleared': self.lines_cleared,
            'held_piece': self.held_piece,
            'preview_queue': self.preview_queue[:],
            'can_swap': self.can_swap
        }
        self.undo_stack.append(state)
        
        # Limit undo stack to 20 states
        if len(self.undo_stack) > 20:
            self.undo_stack.pop(0)
        
        # Clear redo stack when new action is taken
        self.redo_stack = []
    
    def undo_move(self):
        """Undo the last move"""
        if not self.undo_stack or self.game_over or self.editor_mode:
            return
        
        # Save current state to redo stack
        current_state = {
            'board': [row[:] for row in self.board],
            'score': self.score,
            'level': self.level,
            'lines_cleared': self.lines_cleared,
            'held_piece': self.held_piece,
            'preview_queue': self.preview_queue[:],
            'can_swap': self.can_swap
        }
        self.redo_stack.append(current_state)
        
        # Restore previous state
        state = self.undo_stack.pop()
        self.board = state['board']
        self.score = state['score']
        self.level = state['level']
        self.lines_cleared = state['lines_cleared']
        self.held_piece = state['held_piece']
        self.preview_queue = state['preview_queue']
        self.can_swap = state['can_swap']
        
        self.update_display()
    
    def redo_move(self):
        """Redo the last undone move"""
        if not self.redo_stack or self.game_over or self.editor_mode:
            return
        
        # Save current state to undo stack
        current_state = {
            'board': [row[:] for row in self.board],
            'score': self.score,
            'level': self.level,
            'lines_cleared': self.lines_cleared,
            'held_piece': self.held_piece,
            'preview_queue': self.preview_queue[:],
            'can_swap': self.can_swap
        }
        self.undo_stack.append(current_state)
        
        # Restore next state
        state = self.redo_stack.pop()
        self.board = state['board']
        self.score = state['score']
        self.level = state['level']
        self.lines_cleared = state['lines_cleared']
        self.held_piece = state['held_piece']
        self.preview_queue = state['preview_queue']
        self.can_swap = state['can_swap']
        
        self.update_display()
    
    def change_color_scheme(self, scheme_name):
        global COLORS
        self.current_scheme = scheme_name
        COLORS = COLOR_SCHEMES[scheme_name].copy()
        
        # Update current piece color if one exists
        if self.current_shape:
            self.current_color = COLORS[self.current_shape]
        
        # Update all locked pieces on the board to new color scheme
        for row in range(self.ROWS):
            for col in range(self.COLS):
                if self.board[row][col] is not None:
                    # Find which piece type this color belongs to by checking old colors
                    for shape in SHAPES.keys():
                        if self.board[row][col] in [COLOR_SCHEMES[s][shape] for s in COLOR_SCHEMES.keys()]:
                            self.board[row][col] = COLORS[shape]
                            break
        
        self.update_display()
    
    def editor_click(self, event):
        if not self.editor_mode:
            return
        
        col = event.x // self.CELL_SIZE
        row = event.y // self.CELL_SIZE
        
        if 0 <= row < self.ROWS and 0 <= col < self.COLS:
            self.editor_dragging = True
            
            if self.board[row][col] is None:
                # Starting to add blocks
                self.editor_paint_mode = 'add'
                colors = list(COLORS.values())[:-2]  # Exclude empty and grid
                self.board[row][col] = random.choice(colors)
            else:
                # Starting to remove blocks
                self.editor_paint_mode = 'remove'
                self.board[row][col] = None
            
            self.update_display()
    
    def editor_drag(self, event):
        if not self.editor_mode or not self.editor_dragging:
            return
        
        col = event.x // self.CELL_SIZE
        row = event.y // self.CELL_SIZE
        
        if 0 <= row < self.ROWS and 0 <= col < self.COLS:
            if self.editor_paint_mode == 'add' and self.board[row][col] is None:
                colors = list(COLORS.values())[:-2]  # Exclude empty and grid
                self.board[row][col] = random.choice(colors)
                self.update_display()
            elif self.editor_paint_mode == 'remove' and self.board[row][col] is not None:
                self.board[row][col] = None
                self.update_display()
    
    def editor_release(self, event):
        self.editor_dragging = False
        self.editor_paint_mode = None
    
    def editor_hold_click(self, event):
        """Cycle through pieces for the hold slot in editor mode"""
        if not self.editor_mode:
            return
        
        piece_types = list(SHAPES.keys())
        
        if self.held_piece is None:
            self.held_piece = piece_types[0]
        else:
            current_idx = piece_types.index(self.held_piece)
            self.held_piece = piece_types[(current_idx + 1) % len(piece_types)]
        
        self.update_display()
    
    def editor_preview_click(self, event):
        """Cycle through pieces for the preview queue in editor mode"""
        if not self.editor_mode:
            return
        
        # Determine which preview slot was clicked (0, 1, or 2)
        slot = event.y // 120  # Each preview is roughly 110 pixels apart
        if slot < 0 or slot >= 3:
            return
        
        piece_types = list(SHAPES.keys())
        
        # Ensure preview queue has 3 items
        while len(self.preview_queue) < 3:
            self.preview_queue.append(piece_types[0])
        
        current_piece = self.preview_queue[slot]
        current_idx = piece_types.index(current_piece)
        self.preview_queue[slot] = piece_types[(current_idx + 1) % len(piece_types)]
        
        self.update_display()
    
    def toggle_rainbow_mode(self):
        """Easter egg: Rainbow colored pieces"""
        if not self.game_over and not self.editor_mode:
            self.rainbow_mode = not self.rainbow_mode
            status = "ON" if self.rainbow_mode else "OFF"
            messagebox.showinfo("🌈 Rainbow Mode", f"Rainbow Mode: {status}\n\nEach piece gets a random rainbow color!")
            self.update_display()
    
    def toggle_gravity_flip(self):
        """Easter egg: Pieces spawn from bottom instead of top"""
        if not self.game_over and not self.editor_mode:
            self.gravity_flip = not self.gravity_flip
            status = "ON" if self.gravity_flip else "OFF"
            messagebox.showinfo("🔄 Gravity Flip", f"Gravity Flip: {status}\n\nPieces now spawn from the {'bottom' if self.gravity_flip else 'top'} and move {'up' if self.gravity_flip else 'down'}!")
            self.update_display()
    
    def toggle_mario_mode(self):
        """Easter egg: Display Mario characters on blocks"""
        if not self.game_over and not self.editor_mode:
            self.mario_mode = not self.mario_mode
            status = "ON" if self.mario_mode else "OFF"
            messagebox.showinfo("🍄 Mario Mode", f"Mario Mode: {status}\n\nBlocks now feature Mario, Goombas, and Koopas!\nIt's-a me, Tetris!")
            self.update_display()

    def toggle_wrong_mode(self):
        """Easter egg: Toggle between standard Tetris (7 pieces) and Ultimatris (12 pieces)"""
        global SHAPES
        if not self.game_over and not self.editor_mode:
            # Check if currently in Ultimatris mode (has 12 pieces)
            if len(SHAPES) == 12:
                # Switch to standard Tetris (7 pieces)
                messagebox.showinfo("Wrong Mode\n(Incorrectris)", 
                    f"Wrong Mode: ON\n\nSwitching to classic Tetris!\nOnly 7 pieces now.")
                SHAPES = {
                    'I': [[1, 1, 1, 1]],
                    'O': [[1, 1], [1, 1]],
                    'T': [[0, 1, 0], [1, 1, 1]],
                    'S': [[0, 1, 1], [1, 1, 0]],
                    'Z': [[1, 1, 0], [0, 1, 1]],
                    'J': [[1, 0, 0], [1, 1, 1]],
                    'L': [[0, 0, 1], [1, 1, 1]]
                }
                self.root.title("✦ INCORRECTRIS ✦")
            else:
                # Switch to Ultimatris (12 pieces)
                messagebox.showinfo("Wrong Mode\n(Incorrectris)", 
                    f"Wrong Mode: OFF\n\nBack to Incorrectris!\nAll 12 pieces restored.")
                SHAPES = {
                    'I': [[1, 1, 1, 1]],
                    'O': [[1, 1], [1, 1]],
                    'T': [[0, 1, 0], [1, 1, 1]],
                    'S': [[0, 1, 1], [1, 1, 0]],
                    'Z': [[1, 1, 0], [0, 1, 1]],
                    'J': [[1, 0, 0], [1, 1, 1]],
                    'L': [[0, 0, 1], [1, 1, 1]],
                    '_': [[1, 1, 1, 1, 1, 1]],
                    '.': [[1]],
                    '0': [[1, 1, 1], [1, 0, 1], [1, 1, 1]],
                    '=': [[1, 1, 1], [0, 0, 0], [1, 1, 1]],
                    'H': [[1, 0, 1], [1, 1, 1], [1, 0, 1]]
                }
                self.root.title("✦ ULTIMATRIS ✦")
        
            # Clear and regenerate bag and preview queue with valid pieces
            self.bag = []
            self.preview_queue = []
            self.fill_preview_queue()
            
            # If held piece is invalid, clear it
            if self.held_piece and self.held_piece not in SHAPES:
                self.held_piece = None
            
            # Spawn a new valid piece
            self.spawn_piece()
            self.update_display()
    
    def draw_mario_character(self, canvas, x, y, character_type):
        """Draw a simple pixelated Mario character"""
        size = self.CELL_SIZE
        pixel = size // 8  # 8x8 pixel art
        
        # Map piece types to characters
        char_map = {
            'I': 'mario', 'O': 'mario', 'T': 'goomba',
            'S': 'koopa', 'Z': 'koopa', 'J': 'goomba', 'L': 'mario'
        }
        
        if character_type in char_map:
            character = char_map[character_type]
        else:
            character = character_type
        
        # Draw simplified Mario
        if character == 'mario':
            # Red hat
            canvas.create_rectangle(x + pixel*2, y + pixel, x + pixel*6, y + pixel*2, fill='#ff0000', outline='')
            # Face
            canvas.create_rectangle(x + pixel*2, y + pixel*2, x + pixel*6, y + pixel*5, fill='#ffcc99', outline='')
            # Mustache
            canvas.create_rectangle(x + pixel*2, y + pixel*4, x + pixel*6, y + pixel*5, fill='#000000', outline='')
            # Overalls
            canvas.create_rectangle(x + pixel*2, y + pixel*5, x + pixel*6, y + pixel*7, fill='#0000ff', outline='')
        
        # Draw simplified Goomba
        elif character == 'goomba':
            # Body (brown mushroom)
            canvas.create_rectangle(x + pixel*2, y + pixel*2, x + pixel*6, y + pixel*6, fill='#8B4513', outline='')
            # Eyes
            canvas.create_rectangle(x + pixel*3, y + pixel*3, x + pixel*4, y + pixel*4, fill='#ffffff', outline='')
            canvas.create_rectangle(x + pixel*5, y + pixel*3, x + pixel*6, y + pixel*4, fill='#ffffff', outline='')
            # Frown
            canvas.create_rectangle(x + pixel*3, y + pixel*5, x + pixel*5, y + pixel*6, fill='#000000', outline='')
        
        # Draw simplified Koopa
        elif character == 'koopa':
            # Shell (green)
            canvas.create_rectangle(x + pixel*2, y + pixel*2, x + pixel*6, y + pixel*6, fill='#00ff00', outline='')
            # Shell pattern
            canvas.create_rectangle(x + pixel*3, y + pixel*3, x + pixel*5, y + pixel*4, fill='#ffff00', outline='')
            canvas.create_rectangle(x + pixel*3, y + pixel*5, x + pixel*5, y + pixel*6, fill='#ffff00', outline='')
    
    def animate_tetris(self):
        """Animate a rainbow flash when player gets a Tetris"""
        if self.tetris_animation_active:
            self.tetris_animation_frame += 1
            self.update_display()
            
            # Animation lasts for 20 frames (about 1 second)
            if self.tetris_animation_frame < 200:
                self.root.after(50, self.animate_tetris)  # 50ms per frame
            else:
                # End animation
                self.tetris_animation_active = False
                self.tetris_animation_frame = 0
                self.update_display()
    
    def get_ghost_position(self):
        """Calculate where the current piece would land"""
        if not self.current_piece:
            return None
        
        ghost_y = self.current_y
        
        if self.gravity_flip:
            # In gravity flip, ghost goes up
            while not self.check_collision(self.current_piece, self.current_x, ghost_y - 1):
                ghost_y -= 1
        else:
            # Normal mode, ghost goes down
            while not self.check_collision(self.current_piece, self.current_x, ghost_y + 1):
                ghost_y += 1
        
        return ghost_y
    
    def update_display(self):
        # Clear canvases
        self.canvas.delete('all')
        self.hold_canvas.delete('all')
        self.preview_canvas.delete('all')
        
        # Determine background color (for Tetris animation)
        if self.tetris_animation_active:
            # Rainbow flash colors
            rainbow_colors = ['#ff0000', '#ff7f00', '#ffff00', '#00ff00', '#0000ff', '#4b0082', '#9400d3']
            bg_color = rainbow_colors[self.tetris_animation_frame % len(rainbow_colors)]
            self.canvas.config(bg=bg_color)
            self.hold_canvas.config(bg=bg_color)
            self.preview_canvas.config(bg=bg_color)
        else:
            self.canvas.config(bg='#000000')
            self.hold_canvas.config(bg='#000000')
            self.preview_canvas.config(bg='#000000')
        
        # Draw board
        for row in range(self.ROWS):
            for col in range(self.COLS):
                x = col * self.CELL_SIZE
                y = row * self.CELL_SIZE
                color = self.board[row][col] if self.board[row][col] else COLORS['empty']
                self.canvas.create_rectangle(x, y, x + self.CELL_SIZE, y + self.CELL_SIZE,
                                            fill=color, outline=COLORS['grid'], width=1)
                # Add NES-style inner squares to locked blocks
                if self.current_scheme == 'NES' and self.board[row][col] is not None:
                    inner_size = self.CELL_SIZE // 1.8
                    inner_x = x + (self.CELL_SIZE - inner_size) // 2
                    inner_y = y + (self.CELL_SIZE - inner_size) // 2
                    inner_color = self.lighten_color(self.board[row][col])
                    self.canvas.create_rectangle(inner_x, inner_y, 
                                                inner_x + inner_size, inner_y + inner_size,
                                                fill=inner_color, outline='')
                # Mario mode - draw characters on locked blocks
                if self.mario_mode and self.board[row][col] is not None:
                    # Determine character based on row position
                    character_type = ['mario', 'goomba', 'koopa'][row % 3]
                    self.draw_mario_character(self.canvas, x, y, character_type)
        
        # Draw ghost piece (where piece will land)
        if not self.editor_mode and self.current_piece and not self.paused:
            ghost_y = self.get_ghost_position()
            # Only show ghost if it's different from current position
            different_position = (self.gravity_flip and ghost_y < self.current_y) or (not self.gravity_flip and ghost_y > self.current_y)
            if ghost_y is not None and different_position:
                for row_idx, row in enumerate(self.current_piece):
                    for col_idx, cell in enumerate(row):
                        if cell:
                            x = (self.current_x + col_idx) * self.CELL_SIZE
                            y = (ghost_y + row_idx) * self.CELL_SIZE
                            if y >= 0:
                                # Draw ghost with semi-transparent effect (using outline only)
                                self.canvas.create_rectangle(x, y, x + self.CELL_SIZE, y + self.CELL_SIZE,
                                                            fill='', outline=self.current_color, width=2, dash=(4, 4))
        
        # Draw current piece with NES-style detail if applicable
        if not self.editor_mode and self.current_piece and not self.paused:
            for row_idx, row in enumerate(self.current_piece):
                for col_idx, cell in enumerate(row):
                    if cell:
                        x = (self.current_x + col_idx) * self.CELL_SIZE
                        y = (self.current_y + row_idx) * self.CELL_SIZE
                        if y >= 0:
                            self.canvas.create_rectangle(x, y, x + self.CELL_SIZE, y + self.CELL_SIZE,
                                                        fill=self.current_color, outline='#666666', width=2)
                            # Add NES-style inner squares
                            if self.current_scheme == 'NES':
                                inner_size = self.CELL_SIZE // 1.8
                                inner_x = x + (self.CELL_SIZE - inner_size) // 2
                                inner_y = y + (self.CELL_SIZE - inner_size) // 2
                                # Lighter color for inner square
                                inner_color = self.lighten_color(self.current_color)
                                self.canvas.create_rectangle(inner_x, inner_y, 
                                                            inner_x + inner_size, inner_y + inner_size,
                                                            fill=inner_color, outline='')
                            # Mario mode - draw characters
                            if self.mario_mode:
                                self.draw_mario_character(self.canvas, x, y, self.current_shape)
        
        # Draw hold piece
        if self.held_piece:
            self.draw_piece(self.hold_canvas, self.held_piece, COLORS[self.held_piece], 30, 30)
        
        # Draw preview queue
        for i, shape in enumerate(self.preview_queue):
            self.draw_piece(self.preview_canvas, shape, COLORS[shape], 30, 30 + i * 110)
        
        # Draw pause overlay if paused
        if self.paused and not self.editor_mode:
            # Draw semi-transparent overlay
            overlay_width = self.COLS * self.CELL_SIZE
            overlay_height = self.ROWS * self.CELL_SIZE
            self.canvas.create_rectangle(0, 0, overlay_width, overlay_height,
                                        fill='black', stipple='gray50')
            # Draw PAUSED text
            self.canvas.create_text(overlay_width // 2, overlay_height // 2,
                                   text="PAUSED", fill='white',
                                   font=('Arial', 32, 'bold'))
            self.canvas.create_text(overlay_width // 2, overlay_height // 2 + 40,
                                   text="Press P to Resume", fill='white',
                                   font=('Arial', 14))
        
        # Update labels
        self.score_label.config(text=f"Score: {self.score}")
        self.level_label.config(text=f"Level: {self.level}")
        self.lines_label.config(text=f"Lines: {self.lines_cleared}")
    
    def lighten_color(self, color):
        """Create a lighter version of a color for NES-style effect"""
        # Remove the # and convert to RGB
        color = color.lstrip('#')
        r, g, b = int(color[0:2], 16), int(color[2:4], 16), int(color[4:6], 16)
        # Lighten by adding to each channel
        r = min(255, r + 60)
        g = min(255, g + 60)
        b = min(255, b + 60)
        return f'#{r:02x}{g:02x}{b:02x}'
    
    def draw_piece(self, canvas, shape, color, x_offset, y_offset, cell_size=25):
        piece_shape = SHAPES[shape]
        for row_idx, row in enumerate(piece_shape):
            for col_idx, cell in enumerate(row):
                if cell:
                    x = x_offset + col_idx * cell_size
                    y = y_offset + row_idx * cell_size
                    canvas.create_rectangle(x, y, x + cell_size, y + cell_size,
                                          fill=COLORS[shape], outline='#666666', width=1)
                    # Add NES-style inner squares for preview/hold pieces
                    if self.current_scheme == 'NES':
                        inner_size = cell_size // 1.8
                        inner_x = x + (cell_size - inner_size) // 2
                        inner_y = y + (cell_size - inner_size) // 2
                        inner_color = self.lighten_color(COLORS[shape])
                        canvas.create_rectangle(inner_x, inner_y, 
                                              inner_x + inner_size, inner_y + inner_size,
                                              fill=inner_color, outline='')
    
    def game_loop(self):
        if not self.game_over and not self.paused:
            # In gravity flip mode, pieces move up
            if self.gravity_flip:
                self.move(0, -1)  # Move up
            else:
                self.move(0, 1)  # Move down
            
            delay = max(100, 500 - (self.level - 1) * 50)
            self.root.after(delay, self.game_loop)
    
    def save_game(self):
        filename = filedialog.asksaveasfilename(defaultextension=".json",
                                                filetypes=[("JSON files", "*.json")])
        if filename:
            state = {
                'board': self.board,
                'score': self.score,
                'level': self.level,
                'lines_cleared': self.lines_cleared,
                'held_piece': self.held_piece,
                'preview_queue': self.preview_queue,
                'can_swap': self.can_swap
            }
            with open(filename, 'w') as f:
                json.dump(state, f)
            messagebox.showinfo("Save", "Game saved successfully!")
    
    def load_game(self):
        filename = filedialog.askopenfilename(filetypes=[("JSON files", "*.json")])
        if filename:
            try:
                with open(filename, 'r') as f:
                    state = json.load(f)
                
                self.board = state['board']
                self.score = state['score']
                self.level = state['level']
                self.lines_cleared = state['lines_cleared']
                self.held_piece = state['held_piece']
                self.preview_queue = state['preview_queue']
                self.can_swap = state.get('can_swap', True)
                self.game_over = False
                self.paused = False
                self.editor_mode = False
                
                self.spawn_piece()
                self.update_display()
                self.game_loop()
                
                messagebox.showinfo("Load", "Game loaded successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load game: {str(e)}")
    
    def show_controls(self):
        controls_text = """
GAME CONTROLS:
━━━━━━━━━━━━━━━━━━━━━━━━━━
← → : Move piece left/right
↓ : Move piece down (soft drop)
↑ : Rotate piece clockwise
Space : Hard drop (instant drop)
H : Hold/swap current piece
P : Pause/resume game
E : Toggle editor mode

MENU SHORTCUTS:
━━━━━━━━━━━━━━━━━━━━━━━━━━
Ctrl+N : New game
Ctrl+S : Save game
Ctrl+O : Load game
Ctrl+Z : Undo last move
Ctrl+Shift+Z : Redo move

EDITOR MODE:
━━━━━━━━━━━━━━━━━━━━━━━━━━
Click & drag to paint/erase blocks
Create custom board layouts

🎮 SECRET MODES:
━━━━━━━━━━━━━━━━━━━━━━━━━━
Get a Tetris (4 lines) to unlock!
R = Rainbow Mode 🌈
G = Gravity Flip 🔄
M = Mario Mode 🍄
        """
        messagebox.showinfo("Controls", controls_text)
    
    def show_about(self):
        about_text = """
✦ ULTIMATRIS ✦
Version 2.0

Features:
• Classic Tetris gameplay
• 3-piece preview queue
• Hold/swap mechanic
• Ghost piece indicator
• 10 color schemes
• Save/load game states
• Level editor mode
• Undo/Redo functionality
• Progressive difficulty
• Secret game modes!

Created with Python & Tkinter
        """
        messagebox.showinfo("About", about_text)

if __name__ == "__main__":
    root = tk.Tk()
    game = Tetris(root)
    root.mainloop()
