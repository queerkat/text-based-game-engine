#this game engine uses a basic text (.txt) config file
#each choice will be kept in a list with the length being the number of choices
#each choice will be kept as an integer
#the config file will contain the number of each event, starting with blank ("")
#if the choice results in a victory, then the integer will be followed by a "w"
#if the choice results in a loss, then the integer will be followed by a "x"
#then a colon and a space followed by the text to be displayed
#e.g:
#: "first choice! 1 or 2?"
#1x: "you lose!"
#2w: "you win!"
#---
#initialisation
config = open("config.txt", "rt")
lineStages = []
lines = []
LineBlock = []
stage = 0
Continue = True
previousStage = 0
PlayerStory = ""
numberOfChoices = 0
optionalPaths = []
text = []
intBlock = []
PlayerStoryIndex = 0
#---
def checkStageOfConfig(configLine):
  for i in range(len(configLine)):
    if configLine[i:i+1:] == ":":
      if i:
        if configLine[i-1:i:] == "w" or configLine[i-1:i:] == "x":
          return i - 1
        else:
          return i
      else:
        return 0
      break
def checkBlock(configLine):
  for i in range(len(configLine)):
    if configLine[i:i+1:] == ":":
      return configLine[:i:]
      break
#---
for line in config:
  lineStages.append(checkStageOfConfig(line))
  lines.append(line[:len(line)-1:])
  LineBlock.append(checkBlock(line))
  text.append(line[len(checkBlock(line))+3:len(line)-2:])
  intBlock.append(line[:checkStageOfConfig(line):])

while Continue:
  indices = [i for i, x in enumerate(lineStages) if x == stage]
  for i in range(len(indices)):
    if LineBlock[i][:lineStages[i]:] == PlayerStory:
      numberOfChoices += 1
      optionalPaths.append(LineBlock[i][:lineStages[i+1]:])
  
  UserChoice = int(input(text[intBlock.index(PlayerStory)]))
  #do input validation
  PlayerStory += str(UserChoice)
  PlayerStoryIndex = intBlock.index(PlayerStory)
  if intBlock[PlayerStoryIndex] != LineBlock[PlayerStoryIndex]:
    Continue = False
    print(text[intBlock.index(PlayerStory)])
    endType = LineBlock[PlayerStoryIndex][len(LineBlock[PlayerStoryIndex])-1::]
    if endType == "w":
      print("You win!")
    if endType == "x":
      print("You lost")
  optionalPaths = []
  numberOfChoices = 0
  stage += 1

#---
#end
config.close()
