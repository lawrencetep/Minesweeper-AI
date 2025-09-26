def temp():
    currCoord = (self.prevX, self.prevY)

    # Assign current coord value if not already assigned
    if(currCoord not in self.coordVals):
        self.coordVals[currCoord] = number
    if(currCoord not in self.visited):
        self.visited[currCoord] = 999
    # Next action on next coordinate set to defaults
    nextCoord = currCoord
    nextAction = AI.Action.UNCOVER

    # if number = 0, all tiles around safe
    # get all tiles around
    if(self.coordVals[currCoord] == 0):
        # iterate through order
        for coord in self.order:
            # Go around coordinate
            newCoord = (currCoord[0] + coord[0], currCoord[1] + coord[1])
            
            # If wrap around coordinate outside of bounds skip
            if(newCoord[0] not in range(0, self.__rowDimension) or newCoord[1] not in range(0, self.__colDimension)):
                pass
            else:
                # If coordinate has not been visited by AI, add it to queue to visit
                if newCoord not in self.visited:
                    print(f"{newCoord[0] + 1}, {newCoord[1] + 1}")
                    # Note coordinate has been visited by AI
                    self.visited[newCoord] = 999

                    # Add to queue to visit
                    self.q.put(newCoord)
                else:
                    pass
    else:
        #if q is not empty, put non 0 value in qNums
        if(not self.q.empty()):
            #print(f"Queue added:({self.prevX + 1}, {self.prevY + 1})")
            if(len(self.qNums) == 0):
                print(f"Empty qNums, Appending {currCoord[0] + 1}, {currCoord[1] + 1} at front with value {self.coordVals[currCoord]}")
                self.qNums.append(currCoord)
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
                    print(f"Appending {currCoord[0] + 1}, {currCoord[1] + 1} at front with value {self.coordVals[currCoord]}")
                elif (temp == (len(self.qNums) - 1) and before == False):
                    self.qNums.append(currCoord)
                    print(f"Appending {currCoord[0] + 1}, {currCoord[1] + 1} at end with value {self.coordVals[currCoord]}")
                else:
                    self.qNums.insert(temp, currCoord)
                    print(f"Appending {currCoord[0] + 1}, {currCoord[1] + 1} at index {temp} with value {self.coordVals[currCoord]}")
                
            
    
    #If items in queue, next coord will be front of queue
    if(not self.q.empty()):
        nextCoord = self.q.get()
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
        for tempCoord in self.qNums:
            print(f"({tempCoord[0] + 1}, {tempCoord[1] + 1})")
            '''
            tempNum = self.visited[tempCoord]
            tempCord2 = ()
            around = 0

            #list of unexplored areas (potential bombs)
            potBombs = []

            for coord in self.order:
                newCoord = (tempCoord[0] + coord[0], tempCoord[1] + coord[1])
            
                if(newCoord[0] not in range(0, self.__rowDimension) or newCoord[1] not in range(0, self.__colDimension)):
                    around += 1
                    pass
                else:
                    if newCoord in self.visited:
                        around += 1
                    else:
                        if(self.__totalMines != self.__foundMines):
                            #print(f"Potbomb:({newCoord[0] + 1}, {newCoord[1] + 1})")
                            potBombs.append(newCoord)
                        else:
                            #print(f"Putting in queue:({newCoord[0] + 1}, {newCoord[1] + 1})")
                            self.q.put(newCoord)

            if(self.coordVals[tempCoord] == 1):
            '''
        #print(f"Looking at:({tempCoord[0] + 1}, {tempCoord[1] + 1})")
    
    
    #set for coordinate for next iteration
    self.prevX = nextCoord[0]
    self.prevY = nextCoord[1]
    return Action(nextAction, self.prevX, self.prevY)

    """
    # set coordinate value
    self.visited[currCoord] = number
    
    if(self.q.empty() and self.qNums.empty() and self.remainingTiles == 1):
        return Action(AI.Action.LEAVE)

    # if number = 0, get all tiles around
    if(self.visited[(self.prevX, self.prevY)] == 0):
        # iterate through order
        for coord in self.order:
            newCoord = (self.prevX + coord[0], self.prevY + coord[1])
            
            if(newCoord[0] not in range(0, self.__rowDimension) or newCoord[1] not in range(0, self.__colDimension)):
                pass
            else:
                if newCoord not in self.visited:
                    print(f"{newCoord[0] + 1}, {newCoord[1] + 1}")
                    self.visited[newCoord] = 999
                    self.q.put(newCoord)
                else:
                    pass
    else:
        if(not self.q.empty()):
            #print(f"Queue added:({self.prevX + 1}, {self.prevY + 1})")
            self.qNums.put((self.prevX, self.prevY))
        
    if(self.q.empty()):
        #print("Queue empty")
        tempCoord = self.qNums.get()
        tempNum = self.visited[tempCoord]
        tempCord2 = ()
        #print(f"Looking at:({tempCoord[0] + 1}, {tempCoord[1] + 1})")
        around = 0
        potBombs = []

        if(tempNum == 1):
            #   X
            # X 1
            #print(f"Searching around: ({tempCoord[0] + 1}, {tempCoord[1] + 1})")
            for coord in self.order:
                newCoord = (tempCoord[0] + coord[0], tempCoord[1] + coord[1])
            
                if(newCoord[0] not in range(0, self.__rowDimension) or newCoord[1] not in range(0, self.__colDimension)):
                    around += 1
                    pass
                else:
                    if newCoord in self.visited:
                        around += 1
                    else:
                        if(self.__totalMines != self.__foundMines):
                            #print(f"Potbomb:({newCoord[0] + 1}, {newCoord[1] + 1})")
                            potBombs.append(newCoord)
                        else:
                            #print(f"Putting in queue:({newCoord[0] + 1}, {newCoord[1] + 1})")
                            self.q.put(newCoord)
                        

            if (potBombs[0]):
                nextCoord = (potBombs[0][0], potBombs[0][1])
                #print(f"Flagging: ({nextCoord[0] + 1}, {nextCoord[1] + 1})")
                nextAction = AI.Action.FLAG
                #print("Increasing found mines")
                self.__foundMines += 1
                self.remainingTiles -= 1
            else:
                nextCoord = self.q.get()
                #print(f"Getting from queue: ({nextCoord[0] + 1}, {nextCoord[1] + 1})")
        #
        #if (8 - around == tempNum):
        #	for bombCoord in potBombs:
        #		nextCoord = self.q.put(bombCoord)
        #else:
        #	pass
    else:
        nextCoord = self.q.get()
        self.remainingTiles -= 1
    
    self.prevX = nextCoord[0]
    self.prevY = nextCoord[1]
    return Action(nextAction, self.prevX, self.prevY)
    """