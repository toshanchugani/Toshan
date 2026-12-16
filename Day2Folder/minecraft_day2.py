# AT THE END OF LESSON, COPY YOUR CODE FROM MINECRAFT HERE.
# THIS IS SO THAT YOU HAVE A RECORD OF YOUR CODE FROM MINECRAFT CODE BUILDER
# function to tp agent to me
def Teleport():
    agent.teleport_to_player()
    
player.on_chat("tp",Teleport)
def Forward(steps):
    agent.move(FORWARD, steps)

player.on_chat("fw",Forward)

def Back(steps):
    agent.move(BACK, steps)

player.on_chat("back",Back)

def Left(steps):
    agent.move(LEFT, steps)

player.on_chat("left",Left)

def Right(steps):
    agent.move(RIGHT, steps)

player.on_chat("right",Right)

def Down(steps):
    agent.move(DOWN, steps)

player.on_chat("down",Down)

def Up(steps):
    agent.move(UP, steps)

player.on_chat("up",Up)

def TurnLeft():
    agent.turn(TurnDirection.Left)

player.on_chat("turn left",TurnLeft)

def TurnRight():
    agent.turn(TurnDirection.Right)

player.on_chat("turn right",TurnRight)

def ObstacleCourse():
    agent.move(FORWARD, 4)        
    agent.move(LEFT, 4)
    agent.move(FORWARD, 4)
    agent.move(UP, 1)
    agent.move(FORWARD, 1)
    agent.move(UP, 1)
    agent.move(FORWARD, 1)
    agent.move(UP, 1)
    agent.move(FORWARD, 2)
    agent.move(DOWN, 1)
    agent.move(DOWN, 1)
    agent.move(DOWN, 1)
player.on_chat("oc",ObstacleCourse)

def Chop(height):
    for i in range(height):
        agent.destroy(FORWARD)
        agent.collect_all()
        agent.move(UP, 1)
player.on_chat("chop up",Chop)

def Chopdown(height):
    for i in range(height):
        agent.destroy(FORWARD)
        agent.collect_all()
        agent.move(DOWN, 1)
player.on_chat("chopdown",Chopdown)

def Mine(blocks):
    for i in range (blocks):
        agent.destroy(DOWN)
        agent.collect_all()
        agent.move(DOWN,1)

player.on_chat("mine",Mine)

def Wall(length):
    for i in range(length):
        if agent.get_item_count(1) == 0:
            agent.transfer(64, 2,1)
        agent.place(FORWARD)
        agent.move(RIGHT,1)
    agent.move(LEFT,length)
    agent.move(UP,1)

player.on_chat("build", Wall)







