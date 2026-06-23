import os
from enum import Enum, auto
class ZCode:
	class Token(Enum):
		# Let's add the keywords first.
		IMPORT_STMT = auto()
		PRINT_STMT = auto()
		INPUT_STMT = auto()
		INT = auto()
		CHAR = auto()
		BOOL = auto()
		DOUBLE = auto()
		SUB_DEF = auto()
		GOSUB_STMT = auto()
		STR = auto()
		END = auto()
		RETURN_STMT = auto()
		def __repr__(self):
		    return f"{self.__class__.__name__}.{self.name}"
	class Lexer:
		@staticmethod
		def LexLine(Line: str) -> list:
			Temp: list = Line.split()
			End: list = []
			ZCode.TokenMap: dict = {
				"import": ZCode.Token.IMPORT_STMT,
				"print": ZCode.Token.PRINT_STMT,
				"input": ZCode.Token.INPUT_STMT,
				"int": ZCode.Token.INT,
				"char": ZCode.Token.CHAR,
				"bool": ZCode.Token.BOOL,
				"double": ZCode.Token.DOUBLE,
				"sub": ZCode.Token.SUB_DEF,
				"gosub": ZCode.Token.GOSUB_STMT,
				"str": ZCode.Token.STR,
				"end": ZCode.Token.END,
				"return": ZCode.Token.RETURN_STMT
			}
			for i in Temp:
				if ZCode.TokenMap.get(i) != None:
					End.append(ZCode.TokenMap.get(i))
				else:
					End.append(i)
			return End
		@staticmethod
		def LexScript(Script: str) -> list:
			Result: list = []
			for Line in Script.splitlines():
				Result.append(ZCode.Lexer.LexLine(Line))
			return Result
	class Compiler:
		@staticmethod
		def Compile(Script: list) -> list:
			Pointer: int = 0
			Output: list = []
			while Pointer != len(Script):
				Line = Script[Pointer]
				match Line[0]:
					case ZCode.Token.IMPORT_STMT:
						Output.append(f"#include <{''.join(Line[1:])}>")
					case ZCode.Token.PRINT_STMT:
						Output.append(f"std::cout << {' '.join(Line[1:])};")
					case ZCode.Token.INPUT_STMT:
						Output.append(f"std::cin >> {' '.join(Line[1:])};")
					case ZCode.Token.SUB_DEF:
						Output.append(f"auto {' '.join(Line[1:])} " + "{")
					case ZCode.Token.INT:
						Output.append(f"int {' '.join(Line[1:])};")
					case ZCode.Token.CHAR:
						Output.append(f"char {' '.join(Line[1:])};")
					case ZCode.Token.BOOL:
						Output.append(f"bool {' '.join(Line[1:])};")
					case ZCode.Token.DOUBLE:
						Output.append(f"double {' '.join(Line[1:])};")
					case ZCode.Token.STR:
						Output.append(f"char {' '.join(Line[1:])}[];")
					case ZCode.Token.END:
						Output.append("}")
					case ZCode.Token.GOSUB_STMT:
						Output.append(f"{' '.join(Line[1:])};")
					case ZCode.Token.RETURN_STMT:
						Output.append(f"return {' '.join(Line[1:])};")
				Pointer += 1
			return Output
	class Main:
		@staticmethod
		def Intro():
			print("Welcome to ZCode!\nVersion: v0.1\n")
			print("--- About ---")
			print("ZCode is a language I made in one day. I started around 1:00PM, did a few things and worked on it bit by bit as I went through the day, and finished at 9:20PM.")
			print("\nAlso, if the usage below is followed, it should print the entire ZCode script, compiled into C++.\n")
			print("--- Python Usage ---")
			print("from ZCode import *")
			print("import os")
			print(r"print('\n'.join(ZCode.Compiler.Compile(ZCode.Lexer.LexScript(open(os.path.abspath('myfile.zc')).read()))))")
if __name__ == "__main__":
	ZCode.Main.Intro()
