from game_core.models import *

ASCEND_LENGTH = 4

class RuleEngine():
    def __init__(self,p1:Player,p2:Player,board:Board):
        self.p1=p1
        self.p2=p2
        self.board=board
        self.lines=[]

    def get_lines(self,x:int,y:int,player:Player):
        """Return four contiguous owned lines, each ordered through the origin."""
        origin=self.board.get_piece(x,y) # get the origin piece to reduce the repeat piece in lines
        if origin is None or origin.owner != player: # if there is no piece or the piece is others
            return []

        direction_pairs=[
            ((-1,0),(1,0)),
            ((-1,1),(1,-1)),
            ((0,1),(0,-1)),
            ((1,1),(-1,-1))
            ]

        lines:list[list[Piece]]=[]
        for direction_pair in direction_pairs:
            rays:list[list[Piece]]=[] # the two halves of this line
            for dx,dy in direction_pair:
                ray:list[Piece]=[] # pieces in the same direction
                cur_x,cur_y=x,y # the location of current piece
                while True:
                    cur_x+=dx 
                    cur_y+=dy # the pointer of the piece moves in direction
                    try:
                        piece=self.board.get_piece(cur_x,cur_y) # get piece
                        if piece is not None and piece.owner == player: # check if the piece is owned by same player
                            ray.append(piece) # collect the piece with same player in this direction
                        else:
                            break
                    except IndexError: # if out of board,next step
                        break
                rays.append(ray)
            lines.append(rays[0][::-1]+[origin]+rays[1]) # reversed left to make it from [3,2,1] to [1,2,3] then merge the list in same line
        self.lines=lines
        return lines


    def find_ascends(self):
        '''return ASCEND'''
        ascends=[] # ASCEND happens when ASCEND_LENGTH pieces with same player in one line
        for line in self.lines:
            if len(line)>=ASCEND_LENGTH:
                ascends.append(line)
        return ascends

    def calculate_damage(self,ascends:list[list]):
        '''return the total damage'''
        damage=0
        damage+=self.base_damage(ascends)
        return damage

    def base_damage(self,ascends:list[list]):
        '''return the base damage equal to total element in list'''
        return sum(len(line) for line in ascends)

    def is_game_over(self):
        '''return true when game finished'''
        return self.p1.hp <= 0 or self.p2.hp <= 0
    
    def check_winner(self):
        '''return the player with more hp'''
        if self.p1.hp > self.p2.hp:
            return self.p1
        if self.p1.hp < self.p2.hp:
            return self.p2
        else:
            return None
        
    