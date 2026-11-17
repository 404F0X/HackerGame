# Day1
# start making Board
Firstly,I would like to start writing the classes.The class is the first of the program understand the Game
The class will be in game/models.py which responsible to the data type/structure,it should include piece/cell/board in this stage

due to the class reason(the Piece requires Player as the ower),I have to put Player class earlier.

trying to check if the Board class is working well,python raise 
```
PS G:\Hackergame\Game> & g:/Hackergame/.venv/Scripts/python.exe g:/Hackergame/Game/tests/test_board.py
Traceback (most recent call last):
  File "g:\Hackergame\Game\tests\test_board.py", line 1, in <module>
    from game_core.models import Board
ModuleNotFoundError: No module named 'game_core'
```
after doing some research,find the solution is adding pyproject.toml to let the python find the correct root folder of the project.After added the file and `pip install -e .`,it works.
![code](image.png)
![console](image-1.png)

Then I am going to make the methon to allowed the other code to access the board,I'm going to make these methon in this stage
```
get_cell
get_piece
remove_piece
place_piece
```
Finished the code![Board](image-3.png)

starting test:
not working well,because the function raise Error,the program stops.I should find someway to test the Error raise without end program
![Test](image-4.png)

Find that Pytest is a good way to test things,but I need to learm how to use it...
![Error](image-5.png)
Does not work well...I should use `@pytest.mark.parametrize` to pass the paramater in,that also reduse the workload
![Error1](image-6.png)
Error again,
![Error2](image-7.png)
Once a class is instantiated, the resulting instance is distinct from the original class, even if the parameters are identical...

![Erro3](image-8.png),The test_place_vaild_position faild due to the unexpect error,checking the souce code,find that the code `cell=self.get_cell(x,y)` returns `Cell`,than cell.piece=piece(None) due to the init code in cell.change the code from  `Piece(None)` to `None`
Old
![Cell](image-9.png)
New code
![New cell](image-10.png)

![Passed test](image-11.png)
Successfully passed test 20/20

# rule engine