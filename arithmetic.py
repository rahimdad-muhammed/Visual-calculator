import pygame
from sys import exit
import math
from random import randint
# Arithmetic --> + , - , * , /

pygame.init()
screen = pygame.display.set_mode((0,0),pygame.FULLSCREEN)
pygame.display.set_caption("Slope")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 25)

# Getting size of the screen
SCREEN_W, SCREEN_H = screen.get_size()

# Half of the width
half_width = SCREEN_W / 2

# Half of the Height
half_height = SCREEN_H / 2

# Top Rect
class Top:
	def __init__(self):
		super().__init__()

		self.click = click

		self.radius = 20
		
		self.top_rect = pygame.Rect(0,0, half_width, half_height)

	def add_ball(self):
		global add, top_ball_count
		
		if self.top_rect.collidepoint(click) and add:
			top_balls[top_ball_count] = [pygame.Vector2(click), self.radius, 30, "fall"]

			top_ball_count += 1
			add = False
			# ball_count = [(x,y), radius, gravity, "fall", fall_point]

	def keep_inside_and_gravity(self):
		# Apply Gravity
		for i in range(top_ball_count):

			if top_balls[i][3] == "fall" and top_balls[i][0].y < half_height - 25:
				top_balls[i][0].y += top_balls[i][2]
				top_balls[i][2] += 1
			else: # JUMP
				top_balls[i][0].y -= top_balls[i][2]
				top_balls[i][2] -= 1

			# keep inside
			if top_balls[i][0].x > half_width - 25:
				top_balls[i][0].x = half_width - 25

			if top_balls[i][0].x < 25:
				top_balls[i][0].x = 25

			if top_balls[i][0].y > half_height - 25:
				top_balls[i][0].y = half_height - 25
				
				top_balls[i][3] = "jump"

			if top_balls[i][0].y < 25:
				top_balls[i][0].y = 25

				top_balls[i][3] = "fall"
				top_balls[i][2] = 0

			# collision
			

			
	def draw(self):
		pygame.draw.rect(screen, (0,0,0), (self.top_rect), 5, 0)

		for i in range(top_ball_count):
			pygame.draw.circle(screen, (255,0,0), top_balls[i][0], top_balls[i][1])

	def update(self,click,add, top_ball_count):
		self.add_ball()
		self.keep_inside_and_gravity()
		self.draw()



# Bottom Rect
class Bottom:
	def __init__(self):
		super().__init__()

		self.click = click

		self.bottom_rect = pygame.Rect(0, half_height, half_width, half_height)

		self.radius = 20

	def add_ball(self):
		global add, bottom_ball_count
		
		if self.bottom_rect.collidepoint(click) and add:
			bottom_balls[bottom_ball_count] = [pygame.Vector2(click), self.radius, 30, "fall"]

			bottom_ball_count += 1
			add = False
			# ball_count = [(x,y), radius, gravity, "fall", fall_point]

	def keep_inside_and_gravity(self):
		# Apply Gravity
		for i in range(bottom_ball_count):

			if bottom_balls[i][3] == "fall" and bottom_balls[i][0].y < SCREEN_H - 25:
				bottom_balls[i][0].y += bottom_balls[i][2]
				bottom_balls[i][2] += 1
			else: # JUMP
				bottom_balls[i][0].y -= bottom_balls[i][2]
				bottom_balls[i][2] -= 1


			# keep inside
			if bottom_balls[i][0].x > half_width - 25:
				bottom_balls[i][0].x = half_width - 25

			if bottom_balls[i][0].x < 25:
				bottom_balls[i][0].x = 25

			if bottom_balls[i][0].y > SCREEN_H - 25:
				bottom_balls[i][0].y = SCREEN_H - 25
				
				bottom_balls[i][3] = "jump"

			if bottom_balls[i][0].y < half_height + 25:
				bottom_balls[i][0].y = half_height + 25

				bottom_balls[i][3] = "fall"
				bottom_balls[i][2] = 0

			# collision
			

			
	def draw(self):
		pygame.draw.rect(screen, (0,0,0), (self.bottom_rect), 5, 0)

		for i in range(bottom_ball_count):
			pygame.draw.circle(screen, (255,0,0), bottom_balls[i][0], bottom_balls[i][1])

	def update(self,click,add, bottom_ball_count):
		self.add_ball()
		self.keep_inside_and_gravity()
		self.draw()

#################################################################
# Result Rect
class Result:
	def __init__(self):
		super().__init__()
		global result_ball_count, show_result

		self.result_rect = pygame.Rect(half_width, 0, half_width, SCREEN_H)
		
		if operation == "plus" and show_result:
			result_ball_count = top_ball_count + bottom_ball_count
			show_result = False
		if operation == "minus" and show_result:
			result_ball_count = top_ball_count - bottom_ball_count
			show_result = False
		if operation == "multiply" and show_result:
			result_ball_count = top_ball_count * bottom_ball_count
			show_result = False
		if operation == "divide" and show_result:
			result_ball_count = top_ball_count // bottom_ball_count
			show_result = False

	def add_balls(self):
		global show_result
		for i in range(result_ball_count):
			if i not in result_balls:
				result_balls[i] = [pygame.Vector2(randint(half_width + 25, SCREEN_W - 25),randint(25, SCREEN_H - 25)), 20, 40, "fall"]


	def keep_inside_and_gravity(self):
		# Apply Gravity
		for i in range(result_ball_count):

			if result_balls[i][3] == "fall" and result_balls[i][0].y < SCREEN_H - 25:
				result_balls[i][0].y += result_balls[i][2]
				result_balls[i][2] += 1
			else: # JUMP
				result_balls[i][0].y -= result_balls[i][2]
				result_balls[i][2] -= 1

			# keep inside
			if result_balls[i][0].x > SCREEN_W - 25:
				result_balls[i][0].x = SCREEN_W - 25

			if result_balls[i][0].x < half_width + 25:
				result_balls[i][0].x = half_width + 25

			if result_balls[i][0].y > SCREEN_H - 25:
				result_balls[i][0].y = SCREEN_H - 25
				
				result_balls[i][3] = "jump"

			if result_balls[i][0].y < 25:
				result_balls[i][0].y = 25

				result_balls[i][3] = "fall"
				result_balls[i][2] = 0
			
			

	def draw(self):
		pygame.draw.rect(screen,(0,0,0), (self.result_rect), 5, 0)

		for i in range(result_ball_count):
			pygame.draw.circle(screen, (255,0,0), result_balls[i][0], result_balls[i][1])

	def update(self,add, result_ball_count):
		self.add_balls()
		self.keep_inside_and_gravity()
		self.draw()


	#################################################################
# Choose Your Operation
class Choose:
	def __init__(self):
		
		# Create rect for each operation###########
		
		# + : Plus
		self.plus_rect = pygame.Rect(0, 0, 50, 50)
		self.plus_rect.topright = (SCREEN_W, 0)

		# - : Minus
		self.minus_rect = pygame.Rect(0, 0, 50, 50)
		self.minus_rect.topright = self.plus_rect.bottomright

		# * : Multiply
		self.multiply_rect = pygame.Rect(0, 0, 50, 50)
		self.multiply_rect.topright = self.minus_rect.bottomright

		# / : Divide
		self.divide_rect = pygame.Rect(0, 0, 50, 50)
		self.divide_rect.topright = self.multiply_rect.bottomright

		# Clear
		self.clear_rect = pygame.Rect(0, 0, 50, 50)
		self.clear_rect.topright = self.divide_rect.bottomright

		# Symbols of operators############

		# + : Plus symbol
		self.plus_symbol = font.render("+", True, (0,0,0))
		self.plus_symbol_rect = self.plus_symbol.get_rect(center = (self.plus_rect.center))

		# - : Minus symbol
		self.minus_symbol = font.render("-", True, (0,0,0))
		self.minus_symbol_rect = self.minus_symbol.get_rect(center = (self.minus_rect.center))

		# * : Multiply symbol
		self.multiply_symbol = font.render("*", True, (0,0,0))
		self.multiply_symbol_rect = self.multiply_symbol.get_rect(center = (self.multiply_rect.center))

		# / : Divide symbol
		self.divide_symbol = font.render("/", True, (0,0,0))
		self.divide_symbol_rect = self.divide_symbol.get_rect(center = (self.divide_rect.center))

		# Clear symbol
		self.clear_symbol = font.render("clear", True, (0,0,0))
		self.clear_symbol_rect = self.clear_symbol.get_rect(center = (self.clear_rect.center))

	def choose(self):
		global operation, show_result
		if self.plus_rect.collidepoint(click):
			operation = "plus"
			show_result = True

		if self.minus_rect.collidepoint(click):
			operation = "minus"
			show_result = True

		if self.multiply_rect.collidepoint(click):
			operation = "multiply"
			show_result = True

		if self.divide_rect.collidepoint(click):
			operation = "divide"
			show_result = True

		if self.clear_rect.collidepoint(click):
			operation = "clear"
			show_result = True

	def operation(self):

		global operation, top_ball_count, bottom_ball_count
		# clear
		if operation == "clear":
			bottom_balls.clear()
			top_balls.clear()
			top_ball_count = 0
			bottom_ball_count = 0
			operation = "plus"
			


	def draw(self):
		# Draw Rectangles

		# plus_rect hover
		if self.plus_rect.collidepoint(hover):
			pygame.draw.rect(screen, (128,128,255), (self.plus_rect), 0, 5)
		else:
			pygame.draw.rect(screen, (0,0,255),self.plus_rect, 0, 5)

		# minus_rect hover
		if self.minus_rect.collidepoint(hover):
			pygame.draw.rect(screen, (128,128,255), (self.minus_rect), 0, 5)
		else:
			pygame.draw.rect(screen, (0,0,255), (self.minus_rect), 0, 5)

		# multiply_rect hover
		if self.multiply_rect.collidepoint(hover):
			pygame.draw.rect(screen, (128,128,255), (self.multiply_rect), 0, 5)
		else:
			pygame.draw.rect(screen, (0,0,255), (self.multiply_rect), 0, 5)

		# divide_rect hover
		if self.divide_rect.collidepoint(hover):
			pygame.draw.rect(screen, (128,128,255), (self.divide_rect), 0, 5)
		else:
			pygame.draw.rect(screen, (0,0,255), (self.divide_rect), 0, 5)

		# clear_rect hover
		if self.clear_rect.collidepoint(hover):
			pygame.draw.rect(screen, (128,128,255), (self.clear_rect), 0, 5)
		else:
			pygame.draw.rect(screen, (0,0,255), self.clear_rect, 0, 5)

		# Draw Symbols
		screen.blit(self.plus_symbol, self.plus_symbol_rect)
		screen.blit(self.minus_symbol, self.minus_symbol_rect)
		screen.blit(self.multiply_symbol, self.multiply_symbol_rect)
		screen.blit(self.divide_symbol, self.divide_symbol_rect)
		screen.blit(self.clear_symbol, self.clear_symbol_rect)
		

	def update(self, hover, click, operation,top_ball_count,bottom_ball_count):
		self.choose()
		self.operation()
		self.draw()
	




# GAME LOOP
operation = "plus"
click = (Choose().plus_rect.x, Choose().plus_rect.y)
add = False
hover = (0,0)
top_balls = {}
top_ball_count = 0
bottom_balls = {}
bottom_ball_count = 0
result_balls = {}
result_ball_count = 0
show_result = False
while True:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			pygame.quit()
			exit()

		if event.type == pygame.MOUSEMOTION:
			hover = event.pos

		if event.type == pygame.MOUSEBUTTONDOWN:
			click = event.pos
			add = True
			

	# Background
	screen.fill((255,255,255))


	

	# Top Rect
	Top().update(click,add, top_ball_count)

	# Bottom Rect
	Bottom().update(click,add, bottom_ball_count)

	# Result Rect
	Result().update(add, result_ball_count)


	# Operations Rect
	Choose().update(hover, click, operation, top_ball_count, bottom_ball_count)
	




	


	

	pygame.display.update()
	clock.tick(60)

