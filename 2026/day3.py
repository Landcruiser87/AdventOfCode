import os
import sys
#Add the dir above day run as path for easy import
root_folder = os.path.abspath(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(root_folder)
from utils import support
from utils.loc import linecount
from utils.support import logger, console, log_time
from dataclasses import dataclass, field
from itertools import combinations
from collections import deque

#Set day/year global variables
DAY:int = 3 #datetime.now().day
YEAR:int = 2026 #datetime.now().year

@dataclass
class Perichor():
    height     :int = 0
    width      :int = 0
    part       :int = 0
    fmap       :list = field(default_factory=list)
    points     :list = field(default_factory=list)
    points_set :list = field(default_factory=set)
    visited    :set = field(default_factory=set)
    
    def subtract(self, start:int, finish:int):
        return start - finish

    def combine(self, start:int, finish:int):
        return start + finish
    
    def onboard(self, point:tuple) -> bool:
        x = point[0]
        y = point[1]
        if (x < 0) | (x >= self.height):
            return False
        elif (y < 0) | (y >= self.width):
            return False
        else:
            return True
    
    def rotate_squares(self):
        #Instead of focusing on the row, now we'll make all point combinations,
        #rotate them by taking the negative difference of the two point
        #combinations and treat that as the first part of the square no matter what
        for p1, p2 in combinations(self.points, 2):
            dr = p2[0] - p1[0]
            dc = p2[1] - p1[1]

            # Check both 90-degree rotations from edge (p1, p2)
            for rot_r, rot_c in ((-dc, dr), (dc, -dr)):
                p3 = (p1[0] + rot_r, p1[1] + rot_c)
                p4 = (p2[0] + rot_r, p2[1] + rot_c)

                if p3 in self.points_set and p4 in self.points_set:
                    square = frozenset((p1, p2, p3, p4))
                    self.visited.add(square)

    def is_square(self, point:tuple)->bool:
        row_possibles = [x for x in self.points if x[0] == point[0]]
        #Generate all pair combinations along each row
        combos = deque(combinations(row_possibles, 2))
        while combos:
            r_possible = combos.popleft()
            #Grab horizontal possibilities
            if r_possible[0][1] < r_possible[1][1]:
                dist = self.subtract(r_possible[1][1], r_possible[0][1])
            else:
                dist = self.combine(r_possible[0][1], r_possible[1][1])

            #Grab Vertical, check if onboard and if it's in self.points
            vert_p = (r_possible[0][0] + dist, r_possible[0][1])
            if self.onboard(vert_p) and vert_p in self.points:
                if r_possible[0][0] < vert_p[0]:
                    dist_dos = self.subtract(vert_p[0], r_possible[0][0])
                else:
                    dist_dos = self.combine(r_possible[0][0], vert_p[0])
            else:
                continue

            if dist != dist_dos:
                continue

            diag_p = r_possible[0][0] + dist, r_possible[0][1] + dist_dos
            if diag_p in self.points:
                square:frozenset = frozenset((r_possible[0], r_possible[1], vert_p, diag_p))
                if square not in self.visited:
                    self.visited.add(square)

    def map_trees(self):
        self.height = len(self.fmap)
        self.width = len(self.fmap[0])
        for row in range(self.height):
            for col in range(self.width):
                if self.fmap[row][col] == "#":
                    self.points.append((row, col))
        self.points_set = set(self.points)

    def count_squares(self):
        self.map_trees()
        if self.part == 1:
            for point in self.points:
                self.is_square(point)
        else:
            self.rotate_squares()    
    #Layout
    ###### > dist
    #
    #
    #
    #
    #dist_dos
    #v    
def problem_solver(dataset:list, part:int)->int:
    forest = Perichor(fmap=dataset)
    forest.part = part
    forest.count_squares()
    return len(forest.visited)

@log_time
def part_A():
    logger.info("Solving part A")
    #to check your cache status when you need cache nooooow call J.... G.... WENTWORTH. 
    support._877_cache_now()
    #Pull puzzle description and testdata
    tellstory, testdata = support.pull_puzzle(DAY, YEAR, 1, False, -3, strip=True)
    console.log(f"{tellstory}")
    logger.info("testdata table")
    [logger.info(row) for row in testdata]
    #Solve puzzle w/testcase
    testcase = problem_solver(testdata, 1)
    #Assert testcase
    assert testcase == 2, f"Test case A failed returned:{testcase}"
    logger.info(f"Test case passed for part A")
    #Solve puzzle with full dataset
    answerA = problem_solver(data, 1)
    return answerA

@log_time
def part_B():
    logger.info("Solving part B")
    #Check cache status
    support._877_cache_now()
    #Pull puzzle description and testdata
    tellstory, testdata = support.pull_puzzle(DAY, YEAR, 2, False, -2, strip=False)
    console.log(f"{tellstory}")
    [logger.info(row) for row in testdata]
    #Solve puzzle w/testcase
    testcase = problem_solver(testdata, 2)
    #Assert testcase
    assert testcase == 5, f"Test case B failed returned:{testcase}"
    logger.info(f"Test case: {testcase} passed for part B")
    #Solve puzzle with full dataset
    answerB = problem_solver(data, 2)
    return answerB

def main():
    global data
    data = support.pull_inputdata(DAY, YEAR, strip=False)
    # Solve part A
    resultA = part_A()
    fails = [63, 78]
    if resultA in fails:
        logger.warning(f"Answer already submitted\nAnswer: {resultA}")
        exit()
    else:
        logger.info(f"part A possible solution: \n{resultA}\n")
    # support.submit_answer(DAY, YEAR, 1, resultA)

    #Solve part B
    resultB = part_B()
    fails = []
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
    support._877_cache_now(".cache", True)
    
if __name__ == "__main__":
    main()

########################################################
#Notes
#Part A Notes
#Today's problem looks to be counting squares (aka trees)
#Artificial tree's have been evenly placed throughout the 
#forest (test grid).  Our job is to count them

#So...  lets look for tree's in the same row. 
#Generate all coordinate combinations
#Store visited coords in a frozenset and iterate
########################################################
#Part B Notes
#Annoyingly, we now learned the map can be rotated in any orientation
#I think i can just flip the signs of the points as we look for squares?
#Having a tougher time with part b