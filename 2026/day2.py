import os
import sys
#Add the dir above day run as path for easy import
root_folder = os.path.abspath(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(root_folder)
from utils import support
from utils.loc import linecount
from utils.support import logger, console, log_time
from dataclasses import dataclass
from collections import Counter
from itertools import cycle

#Set day/year global variables
DAY:int = 2 #datetime.now().day
YEAR:int = 2026 #datetime.now().year

@dataclass
class Optimus():
    robot_path : str = ""
    def calc_distance(self, path: str | None = None) -> int:
        target = self.robot_path if path is None else path
        distance : int = 0
        colors   : cycle = cycle("roygbv")
        next(colors)
        for command in target:
            distance += next(
                dist for dist, color in enumerate(colors, start=1)
                if color == command
            )
        return distance
    
    def walk_it_out(self, part:int) -> int:
        if part == 1:
            return self.calc_distance()
            
        if part == 2:
            self.robot_path = "".join(sorted(self.robot_path, key=self.calc_distance, reverse=True))
            return self.calc_distance()
    
def problem_solver(dataset:str, part:int) -> int:
    robot = Optimus(robot_path=dataset)
    return robot.walk_it_out(part)

@log_time
def part_A():
    logger.info("Solving part A")
    #to check your cache status when you need cache nooooow call J.... G.... WENTWORTH. 
    support._877_cache_now()
    #Pull puzzle description and testdata
    tellstory, testdata = support.pull_puzzle(DAY, YEAR, 1, False, -1, strip=True)
    console.log(f"{tellstory}")
    logger.info("testdata table")
    [logger.info(row) for row in testdata]
    #Solve puzzle w/testcase
    testcase = problem_solver(testdata[0], 1)
    #Assert testcase
    assert testcase == 53, f"Test case A failed returned:{testcase}"
    logger.info(f"Test case passed for part A")
    #Solve puzzle with full dataset
    answerA = problem_solver(data[0], 1)
    return answerA

@log_time
def part_B():
    logger.info("Solving part B")
    #Check cache status
    support._877_cache_now()
    #Pull puzzle description and testdata
    tellstory, testdata = support.pull_puzzle(DAY, YEAR, 2, False, -1, strip=True)
    console.log(f"{tellstory}")
    [logger.info(row) for row in testdata]
    #Solve puzzle w/testcase
    testcase = problem_solver(testdata[0], 2)
    #Assert testcase
    assert testcase == 283, f"Test case B failed returned:{testcase}"
    logger.info(f"Test case: {testcase} passed for part B")
    #Solve puzzle with full dataset
    answerB = problem_solver(data[0], 2)
    return answerB

def main():
    global data
    data = support.pull_inputdata(DAY, YEAR, strip=True)
    # Solve part A
    resultA = part_A()
    fails = [3909]
    if resultA in fails:
        logger.warning(f"Answer already submitted\nAnswer: {resultA}")
        exit()
    else:
        logger.info(f"part A possible solution: \n{resultA}\n")
    # support.submit_answer(DAY, YEAR, 1, resultA)

    #Solve part B
    resultB = part_B()
    fails = [13457]
    if resultB in fails:
        logger.warning(f"Answer already submitted\nAnswer: {resultB}")
        exit()
    else:
        logger.info(f"part B possible solution: \n{resultB}\n")
    # support.submit_answer(DAY, YEAR, 2, resultB)

    #Recurse lines of code
    LOC = linecount(f'./{YEAR}/day{DAY}.py')
    logger.info(f"Lines of code: {LOC}")

    #Delete the cache after submission
    # support._877_cache_now(".cache", True)

if __name__ == "__main__":
    main()

########################################################
#Notes
#Part A Notes
#For today's funzone we're following a robot as they traverse a farm in a series of color based
# patterns.  roygbv are the options with their appropriate lettering.  Our robot has a directional
# program that goes to the next indicated waypoint color.  We want to track the current
# position of the robot as it traverses a large string of color options.  We return the 
# distance the robot traveled.  

########################################################
#Part B Notes
#I should just need to sort the list and use the function as the key.  That would rearrange the list
#by distance.