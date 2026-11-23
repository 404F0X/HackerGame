import pytest
from game_core.models import Board,Cell,Piece,Player
from game_core.rules import RuleEngine

@pytest.fixture
def board():
    return Board(10,10)

@pytest.fixture
def P1():
    return Player("Player1","1")

@pytest.fixture
def P2():
    return Player("Player2","2")

@pytest.fixture
def rule(P1,P2,board):
    return RuleEngine(P1,P2,board)


def place_all(board,player,coords):
    '''Make the place pieces eaiser'''
    for x,y in coords:
        board.place_piece(x,y,player)

@pytest.mark.parametrize(
    "player, x, y",
    [
        ("P1", 5, 5),
        ("P2", 5, 5),
        ("P1", 0, 0),
        ("P2", 0, 0),
    ]
)
def test_get_lines_empty_cell(rule, P1, P2, player, x, y):  # no piece at origin
    players = {"P1": P1, "P2": P2}
    assert rule.get_lines(x, y, players[player]) == []


@pytest.mark.parametrize(
    "player, x, y",
    [
        ("P1", 5, 5),
        ("P2", 5, 5),
        ("P1", 0, 0),
        ("P2", 0, 0),
    ]
)
def test_get_lines_single_piece(rule,board,P1,P2,player,x,y):
    '''test if there is only one piece'''
    players={"P1":P1,"P2":P2}
    board.place_piece(x,y,players[player])
    lines=rule.get_lines(x,y,players[player])
    assert len(lines)==4
    for line in lines:
        assert len(line)==1
    assert rule.is_game_over() is False
    assert rule.check_winner() is None



@pytest.mark.parametrize(
    "coords, x, y, expected",
    [
        ([(0,0),(1,0),(2,0),(3,0)],3,0,1), # horizontal,origin at end
        ([(0,0),(1,0),(2,0),(3,0)],1,0,1), # horizontal,origin in middle
        ([(5,0),(5,1),(5,2),(5,3)],5,0,1), # vertical
        ([(0,0),(1,1),(2,2),(3,3)],2,2,1), # diagonal
        ([(0,3),(1,2),(2,1),(3,0)],0,3,1), # anti-diagonal
        ([(0,0),(1,0),(2,0),(3,0),(4,0)],4,0,1), # 5 in line still 1 ASCEND
        ([(0,0),(1,0),(2,0)],2,0,0), # only 3,no ASCEND
        ([(0,0),(1,0),(3,0),(4,0)],1,0,0), # gap in line,no ASCEND
        ([(3,0),(3,1),(3,2),(0,3),(1,3),(2,3),(3,3)],3,3,2), # cross,2 ASCEND
        ([(6,9),(7,9),(8,9),(9,9)],9,9,1), # at the corner of board
    ]
)
def test_find_ascends(board,P1,rule,coords,x,y,expected):
    place_all(board,P1,coords)
    rule.get_lines(x,y,P1)
    assert len(rule.find_ascends())==expected



def test_find_ascends_blocked_by_other_player(board,rule,P1,P2): # if P2's piece breaks P1's line
    place_all(board,P1,[(0,0),(1,0),(3,0),(4,0)])
    board.place_piece(2,0,P2)
    rule.get_lines(1,0,P1)
    assert rule.find_ascends()==[]


@pytest.mark.parametrize(
    "lengths, expected",
    [
        ([],0), # no ASCEND
        ([4],4), # one ASCEND
        ([5],5), # one long ASCEND
        ([4,4],8), # two ASCEND
    ]
)
def test_base_damage(rule,P1,lengths,expected):
    ascends=[[Piece(P1)]*length for length in lengths] # only the length matters
    assert rule.base_damage(ascends)==expected

@pytest.mark.parametrize(
    "lengths, expected",
    [
        ([4],4),
        ([4,4],8),
    ]
)
def test_calculate_damage(rule,P1,lengths,expected):
    ascends=[[Piece(P1)]*length for length in lengths]
    assert rule.calculate_damage(ascends)==expected


@pytest.mark.parametrize(
    "hp1, hp2, expected",
    [
        (6,6,False), # start of game
        (1,6,False), # still alive
        (0,6,True), # P1 hp is 0
        (6,-2,True), # P2 hp below 0
        (0,0,True), # both dead
    ]
)
def test_is_game_over(rule,P1,P2,hp1,hp2,expected):
    P1.hp=hp1
    P2.hp=hp2
    assert rule.is_game_over()==expected

@pytest.mark.parametrize(
    "hp1, hp2, expected",
    [
        (0,3,"P2"), # P1 dead,P2 wins
        (4,-1,"P1"), # P2 dead,P1 wins
        (-1,0,"P2"), # both dead,more hp wins
        (0,0,None), # same hp,no winner
    ]
)
def test_check_winner(rule, P1, P2, hp1, hp2, expected):
    P1.hp = hp1
    P2.hp = hp2
    players = {"P1": P1, "P2": P2, None: None}
    assert rule.check_winner() is players[expected]