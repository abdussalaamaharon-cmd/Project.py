# Neon Maze
    #### Video Demo:  <(https://www.loom.com/share/867949f34b2c46069fc46c2b38ae62cc)>
    #### Description:
    Original 2D game using python
    
Vintage Maze Game – Project Explanation
Neon Maze is an original 2D arcade game developed using Python. The project recreates the excitement of traditional maze games of the 80s by combining retro gaming elements with modern visual effects, interactive gameplay, with the ability to have a two-player competitive experience. The main objective is to navigate through a maze, collect points, avoid ghosts, and compete to achieve the highest score while attempting to clear the entire maze.

1. Project Overview
Neon Maze Game was developed using Python and various plugins. Tkinter for example provides the graphical interface, allowing the game to display the maze, characters, collectibles, ghosts, and score information.

The game features a grid-based environment containing walls, pathways, regular pellets, and special power orbs. Players move through the maze while avoiding ghosts that attempt to chase them. The design uses a dark background with neon-inspired colors to create a nostalgic arcade atmosphere.

The game is designed for one or two players, making it possible for friends to compete on the same computer.

2. Game Design and Environment
The maze consists of a 21-column by 17-row grid. Each grid cell represents a specific part of the playing environment. Walls prevent players and enemies from moving through certain areas, while open spaces provide pathways for navigation.

The game uses different symbols to represent objects within the maze:
- Walls (#): Prevent players and ghosts from passing through containg their path.
- Pellets (.): Regular collectibles that award players 10 points.
- Power Orbs (o): Special collectibles that award 50 points and temporarily activate a power mode allowing them to attack the gosts.
- Empty Spaces: Allow characters to move freely.
The game environment uses blue walls, glowing collectibles, colorful characters, and animated effects to recreate the visual experience of vintage arcade games.
3. Player Controls and Gameplay
The game supportsone and two player mode, two player mode has independent controls.

Player 1 uses the keyboard arrow keys to move up, down, left, and right.

Player 2 uses the Z, Q, S, and D keys to control movement.

Both players begin with three lives and their own starting positions. Each player has a separate score displayed on the screen.

The objective is to collect as many pellets as possible while avoiding collisions with ghosts. Players must navigate carefully because losing all three lives results in elimination from the game.

The game also includes keyboard shortcuts:
- Spacebar pauses or resumes gameplay.
- R restarts the game.
- Escape closes the application.
4. Enemy AI and Ghost Movement
One of the important features of the project is its enemy movement system.

The game includes three ghosts, each with a different color. These enemies move throughout the maze and attempt to chase the nearest active player.

The ghosts generally select a direction that reduces the distance to their target.

When a player collects a power orb, the ghosts temporarily become vulnerable. Instead of chasing players, they move away from them. This gives players an opportunity to earn additional points.
5. Scoring and Power-Ups
The scoring system encourages players to explore the maze and collect items.

Regular pellets award 10 points, while special power orbs award 50 points.

When a player collects a power orb, the game activates a temporary power mode. During this period, players can collide with ghosts without losing lives. Instead, they receive 200 additional points, and the defeated ghost returns to its original position.

This mechanic introduces strategy because players must decide when to collect power orbs and how to use the temporary advantage.
6. Graphics and User Interface
The game uses Tkinter Canvas to create its graphics and animations.

The visual interface includes:
- A dark navy background.
- Blue maze walls with highlighted borders.
- Glowing collectible objects.
- Yellow and turquoise player characters.
- Three colorful ghost enemies.
- A scoreboard displaying player scores and remaining lives.
- Pause and game-over messages.
The player characters are animated using graphical shapes, including a moving mouth effect that creates a classic arcade-inspired appearance.
7. Game Logic and Programming Structure
The application uses object-oriented programming through the NeonMaze class. This structure organizes the game into separate methods responsible for different operations.

Important methods include:
- reset(): Initializes the maze, players, enemies, and scores.
- keypress(): Processes keyboard input.
- move_player(): Controls player movement and collectible detection.
- move_ghost(): Controls enemy movement and targeting.
- collisions(): Detects interactions between players and ghosts.
- tick(): Updates the game continuously.
- draw(): Renders the maze, characters, and interface.
The game uses Python's random module to introduce unpredictable enemy movement and Tkinter's scheduling functionality to manage the game loop.
8. Conclusion
The Vintage Maze Game demonstrates how Python can be used to develop an interactive 2D arcade application with graphical interfaces, keyboard controls, artificial intelligence, collision detection, scoring systems, and real-time animations.

The project combines traditional maze gameplay with modern programming concepts to create an entertaining two-player experience. It also provides practical experience in object-oriented programming, game development, event handling, and graphical rendering.

Overall, the project demonstrates the ability to transform a simple arcade concept into a functional desktop game while maintaining the nostalgic atmosphere of vintage maze games.
 
