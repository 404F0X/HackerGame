import pytest
from game_core.models import Board,Cell,Piece,Player
board=Board(10,10)#Create test board
P1=Player("Tom",'1')
P2=Player("Yummy",'2')
@pytest.mark.parametrize(
    "x, y",
    [
        (9, 9),
        (0, 0),
        (0, 9),
        (9, 0),

    ]
)
def test_valid_position(x,y): # for get pieces and cells
    result=board.get_cell(x,y)
    assert result.get_piece() is None
    assert result.x==x
    assert result.y==y


@pytest.mark.parametrize(
    "x, y, expected",
    [
        (9, 10,IndexError),  
        (10, 9,IndexError), 
        (0,10,IndexError), 
        (-1,9,IndexError),
        (0,-1,IndexError),
        (-1,0,IndexError),
        (0,10,IndexError),
        (-1,9,IndexError),
    ]
)
def test_invalid_position(x,y,expected): #for get pieces and cells,if the position is out of board
    with pytest.raises(expected):# it should raise IndexError,will be replaced with customer Error
        board.get_cell(x,y)

@pytest.mark.parametrize(
    "x, y, player",
    [
        (9, 9,P1),
        (0, 0,P2),
        (0, 9,P1),
        (9, 0,P2),
    ]
)
def test_place_vaild_position(x,y,player):
    result = board.place_piece(x,y,player)
    print(result.owner,player)
    assert result.owner == player

@pytest.mark.parametrize(
    "x, y, player, expected",
    [
        (9, 9,P2,ValueError), # if P2 place piece in P1's piece
        (0, 0,P1,ValueError), # if P1 place piece in P1's piece
        (0, 10,P1,IndexError), # if P1 place piece that out of board
        (9, -10,P2,IndexError), # in P2 place piece that out of board
    ]
)
def test_place_invaild_position(x,y,player,expected):
    with pytest.raises(expected):
        result=board.place_piece(x,y,player)

@pytest.mark.parametrize(
    "x, y",
    [
        (9, 9),
        (0, 0),
        (0, 9),
        (9, 0),
    ]
)
def test_remove_vaild_piece(x,y):
    result=board.remove_piece(x,y)
    assert result==(x,y)

@pytest.mark.parametrize(
    "x, y, expected",
    [
        (0, 10,IndexError), 
        (9, -10,IndexError), 
    ]
)
def test_remove_invaild_piece(x,y,expected):
    with pytest.raises(expected):
        result=board.remove_piece(x,y)