# ==============================CS-199==================================
# FILE:			MyAI.py
#
# AUTHOR: 		Justin Chung
#
# DESCRIPTION:	This file contains the MyAI class. You will implement your
#				agent in this file. You will write the 'getAction' function,
#				the constructor, and any additional helper functions.
#
# NOTES: 		- MyAI inherits from the abstract AI class in AI.py.
#
#				- DO NOT MAKE CHANGES TO THIS FILE.
# ==============================CS-199==================================

from AI import AI
from Action import Action
import queue
from collections import deque
import random
import MyAiHelpers

class MyAI( AI ):
	def __init__(self, rowDimension, colDimension, totalMines, startX, startY):

		########################################################################
		#							YOUR CODE BEGINS						   #
		########################################################################
		self.__rowDimension = rowDimension
		self.__colDimension = colDimension
		self.__totalMines = totalMines
		self.__foundMines = 0
		self.prevX = startX
		self.prevY = startY
		# queue of coordinates that need to be visited
		self.q = queue.Queue()

		# queue of visited coordinates that have not been completed
		self.qNums = []
		self.onesList = []
		self.twosList = []
		self.threesList = []
		self.foursList = []
		self.fivesList = []
		self.sixesList = []
		self.sevensList = []
		self.eightsList = []
		self.tempCount = 0
		self.tempMap = {}
		# coordinate has been visited by AI, but not necessarily assigned value
		self.visited = {}
		self.action = ((self.prevX, self.prevY), AI.Action.UNCOVER)
		# value at specific coordinate
		self.coordVals = {}
		self.solved = []
		self.qNumsMem = []
		self.order = [(-1, -1), (-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1)]
		self.remainingTiles = rowDimension * colDimension
		self.totalTiles = rowDimension * colDimension

		#self.q.append((prevX, prevY))
		########################################################################
		#							YOUR CODE ENDS							   #
		########################################################################

		
	def getAction(self, number: int) -> "Action Object":

		########################################################################
		#							YOUR CODE BEGINS						   #
		########################################################################
		# check if previous matches last action
		#print(f"Prev Coords:({self.prevX + 1}, {self.prevY + 1})")
		#print(f"Remaining tiles:{self.remainingTiles}")

		# Current coordinate
		currCoord = (self.prevX, self.prevY)

		# Assign current coord value if not already assigned
		if(currCoord not in self.coordVals):
			self.coordVals[currCoord] = number
			#print(f"{number}")
			if(self.coordVals[currCoord] == -1):
				self.__foundMines += 1
				#print(f"Found mines: {self.__foundMines}")
		if(currCoord not in self.visited):
			self.visited[currCoord] = 999

		if(len(self.coordVals) == self.totalTiles and len(self.qNums) == 0):
			return Action(AI.Action.LEAVE)

		# Next action on next coordinate set to defaults
		nextCoord = currCoord
		nextAction = AI.Action.UNCOVER
		if(self.coordVals[currCoord] == 0):
			print(f"Looking around 0 {currCoord[0] + 1}, {currCoord[1] + 1}")
			self.solved.append(currCoord)
		# if number = 0, all tiles around safe
		# get all tiles around

		#change to is in solved and action is uncover
		if(currCoord in self.solved):
			print(f"Looking around: {currCoord[0] + 1}, {currCoord[1] + 1}")
			# iterate through order
			for coord in self.order:
				# Go around coordinate
				newCoord = (currCoord[0] + coord[0], currCoord[1] + coord[1])
				
				# If wrap around coordinate outside of bounds skip
				if(newCoord[0] not in range(0, self.__colDimension) or newCoord[1] not in range(0, self.__rowDimension)):
					print("Outside of bounds")
					pass
				else:
					# If coordinate has not been visited by AI, add it to queue to visit
					if newCoord not in self.visited:
						#print(f"{newCoord[0] + 1}, {newCoord[1] + 1}")
						# Note coordinate has been visited by AI
						self.visited[newCoord] = 999

						# Add to queue to visit
						self.q.put((newCoord, AI.Action.UNCOVER))
					else:
						pass
		else:
			#if q is not empty, put non 0 value in qNums
			if(currCoord not in self.qNumsMem and self.coordVals[currCoord] != -1):
				if(len(self.qNums) == 0):
					print(f"Empty qNums, Appending {currCoord[0] + 1}, {currCoord[1] + 1} at front with value {self.coordVals[currCoord]}")
					self.qNums.append(currCoord)
					self.qNumsMem.append(currCoord)
				else:
					temp = 0
					before = False
					for index, qCoord in enumerate(self.qNums):
						temp = index
						if (self.coordVals[currCoord] <= self.coordVals[qCoord]):
							before = True
							break
						else:
							pass
					
					if (temp == 0 and before == True):
						self.qNums.insert(0, currCoord)
						self.qNumsMem.append(currCoord)
						print(f"Appending {currCoord[0] + 1}, {currCoord[1] + 1} at front with value {self.coordVals[currCoord]}")
					elif (temp == (len(self.qNums) - 1) and before == False):
						self.qNums.append(currCoord)
						self.qNumsMem.append(currCoord)
						print(f"Appending {currCoord[0] + 1}, {currCoord[1] + 1} at end with value {self.coordVals[currCoord]}")
					else:
						self.qNums.insert(temp, currCoord)
						self.qNumsMem.append(currCoord)
						print(f"Appending {currCoord[0] + 1}, {currCoord[1] + 1} at index {temp} with value {self.coordVals[currCoord]}")
					
				
		
		#If items in queue, next coord will be front of queue
		if(not self.q.empty()):
			self.action = self.q.get()
			self.remainingTiles -= 1
		#no more items to check values of, check qnums
		#items in qnums have been assigned values, but not completely flagged around
		else:
			'''
			Look through each coord in qNums
				Look around working coord
					If areas not explored, could be potential bombs, add to a list
					Take note of how many found bombs are around coord
					If all around are found, add to removal list
				If found bombs is equal to coord value
					All around are safe, add all potential bombs to q
				If amount of potential bombs + found bombs is equal to coord value, they are for sure bombs
					Add potential bombs to queue with action flag
				If None of above conditions are met
					Pass
			Remove all coords in removal list
			If none of qNums are added to q
				Take first element of qNums
				Look around for all potential bombs around 
				Select one of the potential bombs are random
			'''
			#print(len(self.qNums))
			'''
			for index, tempCoord in enumerate(self.qNums):
				print(f"({index + 1}: {tempCoord[0] + 1}, {tempCoord[1] + 1})")
			'''
			noStrats = True
			removalList = []
			for index, tempCoord in enumerate(self.qNums):
				print(f"({index + 1}: {tempCoord[0] + 1}, {tempCoord[1] + 1})")
				tempNum = self.coordVals[tempCoord]
				around = 0
				potentialBombs = []
				aroundBombs = 0
				for coord in self.order:
					newCoord = (tempCoord[0] + coord[0], tempCoord[1] + coord[1])
				
					if(newCoord[0] not in range(0, self.__colDimension) or newCoord[1] not in range(0, self.__rowDimension)):
						around += 1
						pass
					else:
						if newCoord in self.visited:
							around += 1
							if(self.coordVals[newCoord] == -1):
								aroundBombs += 1
						else:
							potentialBombs.append(newCoord)
				
				# If everywhere around coordinate is explored, set it to be removed from qNums
				if(around == 8):
					noStrats = False
					print(f"(Adding to remove list: {tempCoord[0] + 1}, {tempCoord[1] + 1})")
					removalList.append(tempCoord)
				elif(aroundBombs == tempNum):
					noStrats = False
					for notBombs in potentialBombs:
						print(f"(Added: {notBombs[0] + 1}, {notBombs[1] + 1})")
						# self.solved.append(notBombs)
						self.q.put((notBombs, AI.Action.UNCOVER))
				elif(len(potentialBombs) + aroundBombs == tempNum):
					noStrats = False
					for isBombs in potentialBombs:
						self.q.put((isBombs, AI.Action.FLAG))
				else:
					pass
				#if bombs found around coord == coord value, then everywhere around coord is safe
			
			
			#remove solved 
			for removedCoord in removalList:
				print(f"(Removed: {removedCoord[0] + 1}, {removedCoord[1] + 1})")
				self.qNums.remove(removedCoord)
			
			#print("Remaining qNums")
			#for remain in self.qNums:
			#	print(f"({remain[0] + 1}, {remain[1] + 1})")
			
			#do later
			
			if(noStrats == True):
				print("Getting random coord")
				if(len(self.qNums) == 0):
					return Action(AI.Action.LEAVE)
				firstCoord = self.qNums[0]
				potentialCoords = []
				for coord in self.order:
					newCoord = (firstCoord[0] + coord[0], firstCoord[1] + coord[1])
				
					if(newCoord[0] not in range(0, self.__colDimension) or newCoord[1] not in range(0, self.__rowDimension)):
						#around += 1
						pass
					else:
						if newCoord in self.visited:
							pass
							#around += 1
							#if(self.coordVals[newCoord] == -1):
							#	aroundBombs += 1
						else:
							potentialCoords.append(newCoord)
				randIndex = random.randint(0, (len(potentialCoords) - 1))
				self.q.put((potentialCoords[randIndex], AI.Action.UNCOVER))
			else:
				pass
			
			if(not self.q.empty()):
				self.action = self.q.get()
				self.remainingTiles -= 1
			#print(f"Looking at:({tempCoord[0] + 1}, {tempCoord[1] + 1})")
		
		
		#set for coordinate for next iteration
		self.prevX = self.action[0][0]
		self.prevY = self.action[0][1]
		return Action(self.action[1], self.prevX, self.prevY)
		########################################################################
		#							YOUR CODE ENDS							   #
		########################################################################
