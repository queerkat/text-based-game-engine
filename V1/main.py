#this game engine uses a basic text (.txt) config file
#each choice will be kept in a list with the length being the number of choices
#each choice will be kept as an integer
#the config file will contain the number of each event, starting with blank ("")
#if the choice results in a victory, then the integer will be followed by a "w"
#if the choice results in a loss, then the integer will be followed by a "x"
#then a colon followed by the text to be displayed
#e.g:
#: "first choice! 1 or 2?"
#1x:"you lose!"
#2w:"you win!"
#---
#initialisation
config = open("config.txt", "rt")
lineStages = []
lines = []
FullStageOfLine = []
stage = 0
Continue = True
previousStage = 0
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
#---
for i in config:
  lineStages.append(checkStageOfConfig(i))
  FullStageOfLine.append()
  lines.append(i)

while Continue:
  indices = [i for i, x in enumerate(lineStages) if x == stage]

  stage += 1
#---
#end
config.close()
