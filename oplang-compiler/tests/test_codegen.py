"""
Test cases for OPLang code generation.
This file contains test cases for the code generator.
Students should add more test cases here.
"""

from src.utils.nodes import *
from utils import CodeGenerator


def test_001():
    """Test basic class with main method and print statement"""
    ast = Program([
        ClassDecl(
            "Main",
            None,
            [
                MethodDecl(
                    True,  # is_static
                    PrimitiveType("void"),
                    "main",
                    [],
                    BlockStatement([], [
                        MethodInvocationStatement(
                            PostfixExpression(
                                Identifier("print"),
                                [MethodCall("print", [StringLiteral("Hello World")])]
                            )
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Hello World"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected, f"Expected '{expected}', got '{result}'"


def test_002():
    """Test integer literal"""
    ast = Program([
        ClassDecl(
            "Main",
            None,
            [
                MethodDecl(
                    True,
                    PrimitiveType("void"),
                    "main",
                    [],
                    BlockStatement([], [
                        MethodInvocationStatement(
                            PostfixExpression(
                                Identifier("print"),
                                [MethodCall("print", [
                                    PostfixExpression(
                                        Identifier("int2str"),
                                        [MethodCall("int2str", [IntLiteral(42)])]
                                    )
                                ])]
                            )
                        )
                    ])
                )
            ]
        )
    ])
    expected = "42"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected, f"Expected '{expected}', got '{result}'"


def test_003():
    """Test float literal"""
    ast = Program([
        ClassDecl(
            "Main",
            None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("float"), [
                            Variable("x", FloatLiteral(3.14))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeFloat"), [MethodCall("writeFloat", [Identifier("x")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "3.14"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_004():
    """Test boolean literal - true"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [Variable("flag", BoolLiteral(True))])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("flag")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "true"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_005():
    """Test integer addition"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("a", IntLiteral(10))]),
                        VariableDecl(False, PrimitiveType("int"), [Variable("b", IntLiteral(20))]),
                        VariableDecl(False, PrimitiveType("int"), [Variable("c", BinaryOp(Identifier("a"), "+", Identifier("b")))])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [
                                PostfixExpression(Identifier("int2str"), [MethodCall("int2str", [Identifier("c")])])
                            ])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "30"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_006():
    """Test integer subtraction"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("result", BinaryOp(IntLiteral(50), "-", IntLiteral(30)))])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "20"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_007():
    """Test integer multiplication"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("result", BinaryOp(IntLiteral(6), "*", IntLiteral(7)))])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "42"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_008():
    """Test integer division"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("result", BinaryOp(IntLiteral(20), "\\", IntLiteral(5)))])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "4"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_009():
    """Test modulo operation"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("result", BinaryOp(IntLiteral(10), "%", IntLiteral(3)))])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "1"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_010():
    """Test unary minus"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("x", UnaryOp("-", IntLiteral(42)))])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("x")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "-42"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_011():
    """Test if statement - true branch"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([], [
                        IfStatement(
                            BoolLiteral(True),
                            MethodInvocationStatement(
                                PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("Yes")])])
                            ),
                            None
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Yes"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_012():
    """Test if statement - false branch"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([], [
                        IfStatement(
                            BoolLiteral(False),
                            MethodInvocationStatement(
                                PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("Yes")])])
                            ),
                            MethodInvocationStatement(
                                PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("No")])])
                            )
                        )
                    ])
                )
            ]
        )
    ])
    expected = "No"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_013():
    """Test comparison: greater than"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([], [
                        IfStatement(
                            BinaryOp(IntLiteral(5), ">", IntLiteral(3)),
                            MethodInvocationStatement(
                                PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("Greater")])])
                            ),
                            None
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Greater"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_014():
    """Test comparison: less than"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [Variable("flag", BinaryOp(IntLiteral(2), "<", IntLiteral(10)))])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("flag")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "true"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_015():
    """Test comparison: equal"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [Variable("flag", BinaryOp(IntLiteral(7), "==", IntLiteral(7)))])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("flag")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "true"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


# ============================================================================
# Additional Test Cases (016-100)
# ============================================================================

def test_016():
    """Test string concatenation with ^ operator"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("string"), [
                            Variable("s", BinaryOp(StringLiteral("Hello "), "^", StringLiteral("World")))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeStr"), [MethodCall("writeStr", [Identifier("s")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Hello World"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_017():
    """Test string concatenation with int"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("string"), [
                            Variable("s", BinaryOp(StringLiteral("Value: "), "^", IntLiteral(42)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeStr"), [MethodCall("writeStr", [Identifier("s")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Value: 42"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_018():
    """Test type coercion: int + float"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("float"), [
                            Variable("result", BinaryOp(IntLiteral(10), "+", FloatLiteral(5.5)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeFloat"), [MethodCall("writeFloat", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "15.5"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_019():
    """Test type coercion: float + int"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("float"), [
                            Variable("result", BinaryOp(FloatLiteral(3.5), "+", IntLiteral(2)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeFloat"), [MethodCall("writeFloat", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "5.5"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_020():
    """Test type coercion: int * float"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("float"), [
                            Variable("result", BinaryOp(IntLiteral(4), "*", FloatLiteral(2.5)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeFloat"), [MethodCall("writeFloat", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "10.0"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_021():
    """Test empty array literal"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ArrayType(PrimitiveType("int"), 0), [
                            Variable("arr", ArrayLiteral([]))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [IntLiteral(0)])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "0"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_022():
    """Test array literal with multiple elements"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ArrayType(PrimitiveType("int"), 3), [
                            Variable("arr", ArrayLiteral([IntLiteral(1), IntLiteral(2), IntLiteral(3)]))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [
                                PostfixExpression(Identifier("arr"), [ArrayAccess(IntLiteral(1))])
                            ])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "2"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_023():
    """Test integer division \\"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [
                            Variable("result", BinaryOp(IntLiteral(17), "\\", IntLiteral(5)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "3"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_024():
    """Test modulo operator"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [
                            Variable("result", BinaryOp(IntLiteral(17), "%", IntLiteral(5)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "2"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_025():
    """Test logical AND with true result"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [
                            Variable("result", BinaryOp(BoolLiteral(True), "&&", BoolLiteral(True)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "true"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_026():
    """Test logical AND with false result"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [
                            Variable("result", BinaryOp(BoolLiteral(True), "&&", BoolLiteral(False)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "false"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_027():
    """Test logical OR with true result"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [
                            Variable("result", BinaryOp(BoolLiteral(False), "||", BoolLiteral(True)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "true"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_028():
    """Test logical OR with false result"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [
                            Variable("result", BinaryOp(BoolLiteral(False), "||", BoolLiteral(False)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "false"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_029():
    """Test NOT operator with true"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [
                            Variable("result", UnaryOp("!", BoolLiteral(True)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "false"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_030():
    """Test NOT operator with false"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [
                            Variable("result", UnaryOp("!", BoolLiteral(False)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "true"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_031():
    """Test greater than or equal"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [
                            Variable("result", BinaryOp(IntLiteral(5), ">=", IntLiteral(5)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "true"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_032():
    """Test less than or equal"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [
                            Variable("result", BinaryOp(IntLiteral(3), "<=", IntLiteral(5)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "true"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_033():
    """Test not equal"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [
                            Variable("result", BinaryOp(IntLiteral(5), "!=", IntLiteral(10)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "true"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_034():
    """Test for loop - sum 1 to 5"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("i", IntLiteral(0))]),
                        VariableDecl(False, PrimitiveType("int"), [Variable("sum", IntLiteral(0))])
                    ], [
                        ForStatement("i", IntLiteral(1), "to", IntLiteral(5),
                            AssignmentStatement(IdLHS("sum"), BinaryOp(Identifier("sum"), "+", Identifier("i")))
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("sum")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "15"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_035():
    """Test for loop downto"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("i", IntLiteral(0))]),
                        VariableDecl(False, PrimitiveType("int"), [Variable("sum", IntLiteral(0))])
                    ], [
                        ForStatement("i", IntLiteral(5), "downto", IntLiteral(1),
                            AssignmentStatement(IdLHS("sum"), BinaryOp(Identifier("sum"), "+", Identifier("i")))
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("sum")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "15"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_036():
    """Test nested for loops"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("i", IntLiteral(0))]),
                        VariableDecl(False, PrimitiveType("int"), [Variable("j", IntLiteral(0))]),
                        VariableDecl(False, PrimitiveType("int"), [Variable("sum", IntLiteral(0))])
                    ], [
                        ForStatement("i", IntLiteral(1), "to", IntLiteral(3),
                            ForStatement("j", IntLiteral(1), "to", IntLiteral(2),
                                AssignmentStatement(IdLHS("sum"), BinaryOp(Identifier("sum"), "+", IntLiteral(1)))
                            )
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("sum")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "6"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_037():
    """Test break statement"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("i", IntLiteral(0))]),
                        VariableDecl(False, PrimitiveType("int"), [Variable("sum", IntLiteral(0))])
                    ], [
                        ForStatement("i", IntLiteral(1), "to", IntLiteral(10),
                            BlockStatement([], [
                                IfStatement(
                                    BinaryOp(Identifier("i"), ">", IntLiteral(5)),
                                    BreakStatement(),
                                    None
                                ),
                                AssignmentStatement(IdLHS("sum"), BinaryOp(Identifier("sum"), "+", Identifier("i")))
                            ])
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("sum")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "15"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_038():
    """Test continue statement"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("i", IntLiteral(0))]),
                        VariableDecl(False, PrimitiveType("int"), [Variable("sum", IntLiteral(0))])
                    ], [
                        ForStatement("i", IntLiteral(1), "to", IntLiteral(5),
                            BlockStatement([], [
                                IfStatement(
                                    BinaryOp(Identifier("i"), "==", IntLiteral(3)),
                                    ContinueStatement(),
                                    None
                                ),
                                AssignmentStatement(IdLHS("sum"), BinaryOp(Identifier("sum"), "+", Identifier("i")))
                            ])
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("sum")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "12"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_039():
    """Test array assignment"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ArrayType(PrimitiveType("int"), 3), [
                            Variable("arr", ArrayLiteral([IntLiteral(1), IntLiteral(2), IntLiteral(3)]))
                        ])
                    ], [
                        AssignmentStatement(
                            PostfixLHS(PostfixExpression(Identifier("arr"), [ArrayAccess(IntLiteral(1))])),
                            IntLiteral(99)
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [
                                PostfixExpression(Identifier("arr"), [ArrayAccess(IntLiteral(1))])
                            ])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "99"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_040():
    """Test float addition"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("float"), [
                            Variable("result", BinaryOp(FloatLiteral(3.5), "+", FloatLiteral(2.5)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeFloat"), [MethodCall("writeFloat", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "6.0"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_041():
    """Test float subtraction"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("float"), [
                            Variable("result", BinaryOp(FloatLiteral(10.5), "-", FloatLiteral(3.2)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeFloat"), [MethodCall("writeFloat", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "7.3"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_042():
    """Test float multiplication"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("float"), [
                            Variable("result", BinaryOp(FloatLiteral(2.5), "*", FloatLiteral(4.0)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeFloat"), [MethodCall("writeFloat", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "10.0"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_043():
    """Test float division"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("float"), [
                            Variable("result", BinaryOp(FloatLiteral(10.0), "/", FloatLiteral(4.0)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeFloat"), [MethodCall("writeFloat", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "2.5"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_044():
    """Test integer modulo"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [
                            Variable("result", BinaryOp(IntLiteral(17), "%", IntLiteral(5)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "2"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_045():
    """Test logical AND - true case"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [
                            Variable("result", BinaryOp(BoolLiteral(True), "&&", BoolLiteral(True)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "true"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_046():
    """Test logical AND - false case"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [
                            Variable("result", BinaryOp(BoolLiteral(True), "&&", BoolLiteral(False)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "false"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_047():
    """Test logical OR - true case"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [
                            Variable("result", BinaryOp(BoolLiteral(False), "||", BoolLiteral(True)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "true"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_048():
    """Test logical OR - false case"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [
                            Variable("result", BinaryOp(BoolLiteral(False), "||", BoolLiteral(False)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "false"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_049():
    """Test unary negation - integer"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [
                            Variable("result", UnaryOp("-", IntLiteral(42)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "-42"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_050():
    """Test unary negation - float"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("float"), [
                            Variable("result", UnaryOp("-", FloatLiteral(3.14)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeFloat"), [MethodCall("writeFloat", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "-3.14"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_051():
    """Test unary NOT - true to false"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [
                            Variable("result", UnaryOp("!", BoolLiteral(True)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "false"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_052():
    """Test unary NOT - false to true"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [
                            Variable("result", UnaryOp("!", BoolLiteral(False)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "true"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_053():
    """Test complex expression with multiple operators"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [
                            Variable("result", BinaryOp(
                                BinaryOp(IntLiteral(10), "+", IntLiteral(5)),
                                "*",
                                IntLiteral(2)
                            ))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "30"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_054():
    """Test nested if-else"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("x", IntLiteral(15))]),
                        VariableDecl(False, PrimitiveType("int"), [Variable("result", IntLiteral(0))])
                    ], [
                        IfStatement(
                            BinaryOp(Identifier("x"), ">", IntLiteral(10)),
                            IfStatement(
                                BinaryOp(Identifier("x"), "<", IntLiteral(20)),
                                AssignmentStatement(IdLHS("result"), IntLiteral(100)),
                                AssignmentStatement(IdLHS("result"), IntLiteral(200))
                            ),
                            AssignmentStatement(IdLHS("result"), IntLiteral(300))
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "100"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_055():
    """Test comparison chain"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [
                            Variable("result", BinaryOp(
                                BinaryOp(IntLiteral(5), ">", IntLiteral(3)),
                                "&&",
                                BinaryOp(IntLiteral(10), "<", IntLiteral(20))
                            ))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "true"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_056():
    """Test class with constructor"""
    ast = Program([
        ClassDecl(
            "Point", None,
            [
                AttributeDecl(False, False, PrimitiveType("int"), [Variable("x", None), Variable("y", None)]),
                ConstructorDecl("Constructor", [Parameter(PrimitiveType("int"), "a"), Parameter(PrimitiveType("int"), "b")],
                    BlockStatement([], [
                        AssignmentStatement(IdLHS("x"), Identifier("a")),
                        AssignmentStatement(IdLHS("y"), Identifier("b"))
                    ])
                )
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ClassType("Point"), [
                            Variable("p", ObjectCreation("Point", [IntLiteral(10), IntLiteral(20)]))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("Point created")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Point created"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_057():
    """Test class with default constructor (no params)"""
    ast = Program([
        ClassDecl(
            "Empty", None,
            [
                ConstructorDecl("Constructor", [], BlockStatement([], []))
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ClassType("Empty"), [
                            Variable("e", ObjectCreation("Empty", []))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("Empty object")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Empty object"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_058():
    """Test class with destructor"""
    ast = Program([
        ClassDecl(
            "Resource", None,
            [
                DestructorDecl("Destructor", BlockStatement([], []))
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ClassType("Resource"), [
                            Variable("r", ObjectCreation("Resource", []))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("Resource created")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Resource created"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_059():
    """Test class with static attribute"""
    ast = Program([
        ClassDecl(
            "Counter", None,
            [
                AttributeDecl(True, False, PrimitiveType("int"), [Variable("count", IntLiteral(100))])
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("Static attribute test")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Static attribute test"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_060():
    """Test class with static method"""
    ast = Program([
        ClassDecl(
            "Utils", None,
            [
                MethodDecl(
                    True, PrimitiveType("int"), "add", 
                    [Parameter(PrimitiveType("int"), "a"), Parameter(PrimitiveType("int"), "b")],
                    BlockStatement([], [
                        ReturnStatement(BinaryOp(Identifier("a"), "+", Identifier("b")))
                    ])
                )
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [
                            Variable("result", PostfixExpression(
                                Identifier("Utils"),
                                [MethodCall("add", [IntLiteral(5), IntLiteral(7)])]
                            ))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "12"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_061():
    """Test class inheritance"""
    ast = Program([
        ClassDecl(
            "Animal", None,
            [
                AttributeDecl(False, False, PrimitiveType("int"), [Variable("age", None)])
            ]
        ),
        ClassDecl(
            "Dog", "Animal",
            [
                ConstructorDecl("Constructor", [Parameter(PrimitiveType("int"), "a")],
                    BlockStatement([], [
                        AssignmentStatement(IdLHS("age"), Identifier("a"))
                    ])
                )
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ClassType("Dog"), [
                            Variable("dog", ObjectCreation("Dog", [IntLiteral(5)]))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("Dog created")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Dog created"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_062():
    """Test multiple classes"""
    ast = Program([
        ClassDecl(
            "A", None,
            [
                AttributeDecl(False, False, PrimitiveType("int"), [Variable("x", None)])
            ]
        ),
        ClassDecl(
            "B", None,
            [
                AttributeDecl(False, False, PrimitiveType("int"), [Variable("y", None)])
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ClassType("A"), [Variable("a", ObjectCreation("A", []))]),
                        VariableDecl(False, ClassType("B"), [Variable("b", ObjectCreation("B", []))])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("Two objects")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Two objects"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_063():
    """Test instance method (non-static)"""
    ast = Program([
        ClassDecl(
            "Calculator", None,
            [
                MethodDecl(
                    False, PrimitiveType("int"), "multiply",
                    [Parameter(PrimitiveType("int"), "a"), Parameter(PrimitiveType("int"), "b")],
                    BlockStatement([], [
                        ReturnStatement(BinaryOp(Identifier("a"), "*", Identifier("b")))
                    ])
                )
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("Method test")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Method test"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_064():
    """Test method with return value"""
    ast = Program([
        ClassDecl(
            "Math", None,
            [
                MethodDecl(
                    True, PrimitiveType("int"), "square",
                    [Parameter(PrimitiveType("int"), "n")],
                    BlockStatement([], [
                        ReturnStatement(BinaryOp(Identifier("n"), "*", Identifier("n")))
                    ])
                )
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [
                            Variable("result", PostfixExpression(
                                Identifier("Math"),
                                [MethodCall("square", [IntLiteral(7)])]
                            ))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "49"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_065():
    """Test method with multiple parameters"""
    ast = Program([
        ClassDecl(
            "Operations", None,
            [
                MethodDecl(
                    True, PrimitiveType("int"), "sum3",
                    [
                        Parameter(PrimitiveType("int"), "a"),
                        Parameter(PrimitiveType("int"), "b"),
                        Parameter(PrimitiveType("int"), "c")
                    ],
                    BlockStatement([], [
                        ReturnStatement(BinaryOp(BinaryOp(Identifier("a"), "+", Identifier("b")), "+", Identifier("c")))
                    ])
                )
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [
                            Variable("result", PostfixExpression(
                                Identifier("Operations"),
                                [MethodCall("sum3", [IntLiteral(10), IntLiteral(20), IntLiteral(30)])]
                            ))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "60"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_066():
    """Test constructor with multiple parameters"""
    ast = Program([
        ClassDecl(
            "Rectangle", None,
            [
                AttributeDecl(False, False, PrimitiveType("int"), [Variable("width", None), Variable("height", None)]),
                ConstructorDecl("Constructor", [Parameter(PrimitiveType("int"), "w"), Parameter(PrimitiveType("int"), "h")],
                    BlockStatement([], [
                        AssignmentStatement(IdLHS("width"), Identifier("w")),
                        AssignmentStatement(IdLHS("height"), Identifier("h"))
                    ])
                )
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ClassType("Rectangle"), [
                            Variable("rect", ObjectCreation("Rectangle", [IntLiteral(100), IntLiteral(50)]))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("Rectangle")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Rectangle"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_067():
    """Test method returning boolean"""
    ast = Program([
        ClassDecl(
            "Logic", None,
            [
                MethodDecl(
                    True, PrimitiveType("boolean"), "isPositive",
                    [Parameter(PrimitiveType("int"), "n")],
                    BlockStatement([], [
                        ReturnStatement(BinaryOp(Identifier("n"), ">", IntLiteral(0)))
                    ])
                )
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [
                            Variable("result", PostfixExpression(
                                Identifier("Logic"),
                                [MethodCall("isPositive", [IntLiteral(42)])]
                            ))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "true"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_068():
    """Test method returning float"""
    ast = Program([
        ClassDecl(
            "FloatMath", None,
            [
                MethodDecl(
                    True, PrimitiveType("float"), "average",
                    [Parameter(PrimitiveType("float"), "a"), Parameter(PrimitiveType("float"), "b")],
                    BlockStatement([], [
                        ReturnStatement(BinaryOp(BinaryOp(Identifier("a"), "+", Identifier("b")), "/", FloatLiteral(2.0)))
                    ])
                )
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("float"), [
                            Variable("result", PostfixExpression(
                                Identifier("FloatMath"),
                                [MethodCall("average", [FloatLiteral(10.0), FloatLiteral(20.0)])]
                            ))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeFloat"), [MethodCall("writeFloat", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "15.0"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_069():
    """Test class with multiple attributes"""
    ast = Program([
        ClassDecl(
            "Person", None,
            [
                AttributeDecl(False, False, PrimitiveType("int"), [Variable("age", None)]),
                AttributeDecl(False, False, PrimitiveType("float"), [Variable("height", None)]),
                AttributeDecl(False, False, PrimitiveType("boolean"), [Variable("active", None)]),
                ConstructorDecl("Constructor", [], BlockStatement([], [
                    AssignmentStatement(IdLHS("age"), IntLiteral(25)),
                    AssignmentStatement(IdLHS("height"), FloatLiteral(175.5)),
                    AssignmentStatement(IdLHS("active"), BoolLiteral(True))
                ]))
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ClassType("Person"), [
                            Variable("p", ObjectCreation("Person", []))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("Person")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Person"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_070():
    """Test class with both static and instance attributes"""
    ast = Program([
        ClassDecl(
            "Mixed", None,
            [
                AttributeDecl(True, False, PrimitiveType("int"), [Variable("staticVar", IntLiteral(100))]),
                AttributeDecl(False, False, PrimitiveType("int"), [Variable("instanceVar", None)]),
                ConstructorDecl("Constructor", [], BlockStatement([], [
                    AssignmentStatement(IdLHS("instanceVar"), IntLiteral(200))
                ]))
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ClassType("Mixed"), [
                            Variable("m", ObjectCreation("Mixed", []))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("Mixed class")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Mixed class"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_071():
    """Test array of floats"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ArrayType(PrimitiveType("float"), 3), [
                            Variable("arr", ArrayLiteral([FloatLiteral(1.5), FloatLiteral(2.5), FloatLiteral(3.5)]))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeFloat"), [MethodCall("writeFloat", [
                                PostfixExpression(Identifier("arr"), [ArrayAccess(IntLiteral(1))])
                            ])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "2.5"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_072():
    """Test array of booleans"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ArrayType(PrimitiveType("boolean"), 2), [
                            Variable("arr", ArrayLiteral([BoolLiteral(True), BoolLiteral(False)]))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [
                                PostfixExpression(Identifier("arr"), [ArrayAccess(IntLiteral(0))])
                            ])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "true"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_073():
    """Test large array"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ArrayType(PrimitiveType("int"), 10), [
                            Variable("arr", ArrayLiteral([
                                IntLiteral(0), IntLiteral(1), IntLiteral(2), IntLiteral(3), IntLiteral(4),
                                IntLiteral(5), IntLiteral(6), IntLiteral(7), IntLiteral(8), IntLiteral(9)
                            ]))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [
                                PostfixExpression(Identifier("arr"), [ArrayAccess(IntLiteral(7))])
                            ])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "7"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_074():
    """Test array with computed index"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ArrayType(PrimitiveType("int"), 5), [
                            Variable("arr", ArrayLiteral([
                                IntLiteral(10), IntLiteral(20), IntLiteral(30), IntLiteral(40), IntLiteral(50)
                            ]))
                        ]),
                        VariableDecl(False, PrimitiveType("int"), [Variable("index", IntLiteral(2))])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [
                                PostfixExpression(Identifier("arr"), [ArrayAccess(Identifier("index"))])
                            ])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "30"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_075():
    """Test array modification in loop"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ArrayType(PrimitiveType("int"), 3), [
                            Variable("arr", ArrayLiteral([IntLiteral(0), IntLiteral(0), IntLiteral(0)]))
                        ]),
                        VariableDecl(False, PrimitiveType("int"), [Variable("i", IntLiteral(0))])
                    ], [
                        ForStatement("i", IntLiteral(0), "to", IntLiteral(2),
                            AssignmentStatement(
                                PostfixLHS(PostfixExpression(Identifier("arr"), [ArrayAccess(Identifier("i"))])),
                                BinaryOp(Identifier("i"), "*", IntLiteral(10))
                            )
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [
                                PostfixExpression(Identifier("arr"), [ArrayAccess(IntLiteral(2))])
                            ])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "20"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_076():
    """Test string with spaces"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("Hello World Test")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Hello World Test"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_077():
    """Test string with numbers"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("Test123")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Test123"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_078():
    """Test multiple string concatenations"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("string"), [
                            Variable("result", BinaryOp(
                                BinaryOp(StringLiteral("A"), "^", StringLiteral("B")),
                                "^",
                                StringLiteral("C")
                            ))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "ABC"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_079():
    """Test string concatenation with variable"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("string"), [Variable("str", StringLiteral("Hello"))]),
                        VariableDecl(False, PrimitiveType("string"), [
                            Variable("result", BinaryOp(Identifier("str"), "^", StringLiteral(" World")))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Hello World"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_080():
    """Test empty string"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("string"), [Variable("empty", StringLiteral(""))])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("Empty test")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Empty test"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_081():
    """Test array first element"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ArrayType(PrimitiveType("int"), 3), [
                            Variable("arr", ArrayLiteral([IntLiteral(99), IntLiteral(88), IntLiteral(77)]))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [
                                PostfixExpression(Identifier("arr"), [ArrayAccess(IntLiteral(0))])
                            ])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "99"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_082():
    """Test array last element"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ArrayType(PrimitiveType("int"), 5), [
                            Variable("arr", ArrayLiteral([
                                IntLiteral(1), IntLiteral(2), IntLiteral(3), IntLiteral(4), IntLiteral(5)
                            ]))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [
                                PostfixExpression(Identifier("arr"), [ArrayAccess(IntLiteral(4))])
                            ])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "5"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_083():
    """Test single element array"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ArrayType(PrimitiveType("int"), 1), [
                            Variable("arr", ArrayLiteral([IntLiteral(42)]))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [
                                PostfixExpression(Identifier("arr"), [ArrayAccess(IntLiteral(0))])
                            ])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "42"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_084():
    """Test array with negative numbers"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ArrayType(PrimitiveType("int"), 3), [
                            Variable("arr", ArrayLiteral([
                                UnaryOp("-", IntLiteral(10)),
                                UnaryOp("-", IntLiteral(20)),
                                UnaryOp("-", IntLiteral(30))
                            ]))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [
                                PostfixExpression(Identifier("arr"), [ArrayAccess(IntLiteral(1))])
                            ])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "-20"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_085():
    """Test string in variable"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("string"), [Variable("msg", StringLiteral("Success"))])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [Identifier("msg")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Success"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_086():
    """Test zero values"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("zero", IntLiteral(0))])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("zero")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "0"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_087():
    """Test float zero"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("float"), [Variable("zero", FloatLiteral(0.0))])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeFloat"), [MethodCall("writeFloat", [Identifier("zero")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "0.0"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_088():
    """Test large integer"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("big", IntLiteral(999999))])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("big")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "999999"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_089():
    """Test negative float"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("float"), [
                            Variable("neg", UnaryOp("-", FloatLiteral(123.456)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeFloat"), [MethodCall("writeFloat", [Identifier("neg")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "-123.456"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_090():
    """Test multiple variable declarations"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("a", IntLiteral(1))]),
                        VariableDecl(False, PrimitiveType("int"), [Variable("b", IntLiteral(2))]),
                        VariableDecl(False, PrimitiveType("int"), [Variable("c", IntLiteral(3))]),
                        VariableDecl(False, PrimitiveType("int"), [
                            Variable("sum", BinaryOp(BinaryOp(Identifier("a"), "+", Identifier("b")), "+", Identifier("c")))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("sum")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "6"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_091():
    """Test nested blocks"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("x", IntLiteral(10))])
                    ], [
                        BlockStatement([
                            VariableDecl(False, PrimitiveType("int"), [Variable("y", IntLiteral(20))])
                        ], [
                            AssignmentStatement(IdLHS("x"), BinaryOp(Identifier("x"), "+", Identifier("y")))
                        ]),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("x")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "30"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_092():
    """Test if without else - true branch"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("result", IntLiteral(0))])
                    ], [
                        IfStatement(
                            BoolLiteral(True),
                            AssignmentStatement(IdLHS("result"), IntLiteral(100)),
                            None
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "100"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_093():
    """Test if without else - false branch (no change)"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("result", IntLiteral(50))])
                    ], [
                        IfStatement(
                            BoolLiteral(False),
                            AssignmentStatement(IdLHS("result"), IntLiteral(100)),
                            None
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "50"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_094():
    """Test sequential assignments"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("x", IntLiteral(1))])
                    ], [
                        AssignmentStatement(IdLHS("x"), IntLiteral(2)),
                        AssignmentStatement(IdLHS("x"), IntLiteral(3)),
                        AssignmentStatement(IdLHS("x"), IntLiteral(4)),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("x")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "4"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_095():
    """Test mixed arithmetic operations"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [
                            Variable("result", BinaryOp(
                                BinaryOp(IntLiteral(20), "-", IntLiteral(5)),
                                "/",
                                IntLiteral(3)
                            ))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "5"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_096():
    """Test boolean equality"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [
                            Variable("result", BinaryOp(BoolLiteral(True), "==", BoolLiteral(True)))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "true"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_097():
    """Test complex boolean expression"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("boolean"), [
                            Variable("result", BinaryOp(
                                BinaryOp(IntLiteral(5), ">", IntLiteral(3)),
                                "&&",
                                UnaryOp("!", BoolLiteral(False))
                            ))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeBool"), [MethodCall("writeBool", [Identifier("result")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "true"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_098():
    """Test for loop with empty body"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("i", IntLiteral(0))])
                    ], [
                        ForStatement("i", IntLiteral(1), "to", IntLiteral(5),
                            BlockStatement([], [])
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("i")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "6"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_099():
    """Test method with void return"""
    ast = Program([
        ClassDecl(
            "Test", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "doNothing", [],
                    BlockStatement([], [
                        ReturnStatement(None)
                    ])
                )
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("Test"), [MethodCall("doNothing", [])])
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("Done")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Done"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_100():
    """Test comprehensive program with multiple features"""
    ast = Program([
        ClassDecl(
            "Calculator", None,
            [
                MethodDecl(
                    True, PrimitiveType("int"), "factorial",
                    [Parameter(PrimitiveType("int"), "n")],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("result", IntLiteral(1))]),
                        VariableDecl(False, PrimitiveType("int"), [Variable("i", IntLiteral(0))])
                    ], [
                        ForStatement("i", IntLiteral(1), "to", Identifier("n"),
                            AssignmentStatement(IdLHS("result"), BinaryOp(Identifier("result"), "*", Identifier("i")))
                        ),
                        ReturnStatement(Identifier("result"))
                    ])
                )
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [
                            Variable("fact5", PostfixExpression(
                                Identifier("Calculator"),
                                [MethodCall("factorial", [IntLiteral(5)])]
                            ))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("fact5")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "120"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_101():
    """Object array: store objects then print marker"""
    ast = Program([
        ClassDecl(
            "Point", None,
            [
                AttributeDecl(False, False, PrimitiveType("int"), [Variable("x", None), Variable("y", None)]),
                ConstructorDecl("Constructor", [Parameter(PrimitiveType("int"), "a"), Parameter(PrimitiveType("int"), "b")],
                    BlockStatement([], [
                        AssignmentStatement(IdLHS("x"), Identifier("a")),
                        AssignmentStatement(IdLHS("y"), Identifier("b"))
                    ])
                )
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ArrayType(ClassType("Point"), 2), [
                            Variable("arr", ArrayLiteral([
                                ObjectCreation("Point", [IntLiteral(1), IntLiteral(2)]),
                                ObjectCreation("Point", [IntLiteral(3), IntLiteral(4)])
                            ]))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("Objects array")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "Objects array"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_102():
    """Nil in object array then assign new object"""
    ast = Program([
        ClassDecl(
            "Resource", None,
            [
                ConstructorDecl("Constructor", [], BlockStatement([], [])),
                DestructorDecl("Destructor", BlockStatement([], []))
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, ArrayType(ClassType("Resource"), 2), [
                            Variable("arr", ArrayLiteral([NilLiteral(), NilLiteral()]))
                        ])
                    ], [
                        AssignmentStatement(
                            PostfixLHS(PostfixExpression(Identifier("arr"), [ArrayAccess(IntLiteral(1))])),
                            ObjectCreation("Resource", [])
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("print"), [MethodCall("print", [StringLiteral("done")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "done"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_103():
    """Call two static methods across classes and print outputs"""
    ast = Program([
        ClassDecl(
            "U1", None,
            [
                MethodDecl(True, PrimitiveType("int"), "add", [Parameter(PrimitiveType("int"), "a"), Parameter(PrimitiveType("int"), "b")],
                           BlockStatement([], [ReturnStatement(BinaryOp(Identifier("a"), "+", Identifier("b")))]))
            ]
        ),
        ClassDecl(
            "U2", None,
            [
                MethodDecl(True, PrimitiveType("string"), "msg", [], BlockStatement([], [ReturnStatement(StringLiteral("Hello"))]))
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [
                                PostfixExpression(Identifier("U1"), [MethodCall("add", [IntLiteral(3), IntLiteral(4)])])
                            ])])
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeStr"), [MethodCall("writeStr", [
                                PostfixExpression(Identifier("U2"), [MethodCall("msg", [])])
                            ])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "7Hello"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_104():
    """Static float method with mixed operands (int * float)"""
    ast = Program([
        ClassDecl(
            "Math", None,
            [
                MethodDecl(True, PrimitiveType("float"), "muladd", [Parameter(PrimitiveType("int"), "x"), Parameter(PrimitiveType("float"), "y")],
                           BlockStatement([], [ReturnStatement(BinaryOp(Identifier("x"), "*", Identifier("y")))]))
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeFloat"), [MethodCall("writeFloat", [
                                PostfixExpression(Identifier("Math"), [MethodCall("muladd", [IntLiteral(2), FloatLiteral(2.5)])])
                            ])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "5.0"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_105():
    """For loop downto when start == end executes once"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("sum", IntLiteral(0))])
                    ], [
                        ForStatement("i", IntLiteral(5), "downto", IntLiteral(5),
                            AssignmentStatement(IdLHS("sum"), BinaryOp(Identifier("sum"), "+", Identifier("i")))
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("sum")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "5"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_106():
    """For loop to when start > end skips body"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("int"), [Variable("x", IntLiteral(0))])
                    ], [
                        ForStatement("i", IntLiteral(3), "to", IntLiteral(2),
                            AssignmentStatement(IdLHS("x"), IntLiteral(999))
                        ),
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeInt"), [MethodCall("writeInt", [Identifier("x")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "0"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_107():
    """String concatenation using int2str in expression"""
    ast = Program([
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([
                        VariableDecl(False, PrimitiveType("string"), [
                            Variable("s", BinaryOp(
                                StringLiteral("N="), "^",
                                PostfixExpression(Identifier("int2str"), [MethodCall("int2str", [IntLiteral(10)])])
                            ))
                        ])
                    ], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeStr"), [MethodCall("writeStr", [Identifier("s")])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "N=10"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected


def test_108():
    """Static method returns concatenated string"""
    ast = Program([
        ClassDecl(
            "Concat", None,
            [
                MethodDecl(True, PrimitiveType("string"), "ab", [],
                           BlockStatement([], [ReturnStatement(BinaryOp(StringLiteral("A"), "^", StringLiteral("B")))]))
            ]
        ),
        ClassDecl(
            "Main", None,
            [
                MethodDecl(
                    True, PrimitiveType("void"), "main", [],
                    BlockStatement([], [
                        MethodInvocationStatement(
                            PostfixExpression(Identifier("writeStr"), [MethodCall("writeStr", [
                                PostfixExpression(Identifier("Concat"), [MethodCall("ab", [])])
                            ])])
                        )
                    ])
                )
            ]
        )
    ])
    expected = "AB"
    result = CodeGenerator().generate_and_run(ast)
    assert result == expected
