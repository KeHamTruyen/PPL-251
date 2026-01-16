# Generated from d:/Downloads/OPLang/oplang-compiler/src/grammar/OPLang.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .OPLangParser import OPLangParser
else:
    from OPLangParser import OPLangParser

# This class defines a complete listener for a parse tree produced by OPLangParser.
class OPLangListener(ParseTreeListener):

    # Enter a parse tree produced by OPLangParser#program.
    def enterProgram(self, ctx:OPLangParser.ProgramContext):
        pass

    # Exit a parse tree produced by OPLangParser#program.
    def exitProgram(self, ctx:OPLangParser.ProgramContext):
        pass


    # Enter a parse tree produced by OPLangParser#classDecl.
    def enterClassDecl(self, ctx:OPLangParser.ClassDeclContext):
        pass

    # Exit a parse tree produced by OPLangParser#classDecl.
    def exitClassDecl(self, ctx:OPLangParser.ClassDeclContext):
        pass


    # Enter a parse tree produced by OPLangParser#memberDecl.
    def enterMemberDecl(self, ctx:OPLangParser.MemberDeclContext):
        pass

    # Exit a parse tree produced by OPLangParser#memberDecl.
    def exitMemberDecl(self, ctx:OPLangParser.MemberDeclContext):
        pass


    # Enter a parse tree produced by OPLangParser#attributeDecl.
    def enterAttributeDecl(self, ctx:OPLangParser.AttributeDeclContext):
        pass

    # Exit a parse tree produced by OPLangParser#attributeDecl.
    def exitAttributeDecl(self, ctx:OPLangParser.AttributeDeclContext):
        pass


    # Enter a parse tree produced by OPLangParser#refInitMust.
    def enterRefInitMust(self, ctx:OPLangParser.RefInitMustContext):
        pass

    # Exit a parse tree produced by OPLangParser#refInitMust.
    def exitRefInitMust(self, ctx:OPLangParser.RefInitMustContext):
        pass


    # Enter a parse tree produced by OPLangParser#attrInit.
    def enterAttrInit(self, ctx:OPLangParser.AttrInitContext):
        pass

    # Exit a parse tree produced by OPLangParser#attrInit.
    def exitAttrInit(self, ctx:OPLangParser.AttrInitContext):
        pass


    # Enter a parse tree produced by OPLangParser#methodDecl.
    def enterMethodDecl(self, ctx:OPLangParser.MethodDeclContext):
        pass

    # Exit a parse tree produced by OPLangParser#methodDecl.
    def exitMethodDecl(self, ctx:OPLangParser.MethodDeclContext):
        pass


    # Enter a parse tree produced by OPLangParser#constructorDecl.
    def enterConstructorDecl(self, ctx:OPLangParser.ConstructorDeclContext):
        pass

    # Exit a parse tree produced by OPLangParser#constructorDecl.
    def exitConstructorDecl(self, ctx:OPLangParser.ConstructorDeclContext):
        pass


    # Enter a parse tree produced by OPLangParser#destructorDecl.
    def enterDestructorDecl(self, ctx:OPLangParser.DestructorDeclContext):
        pass

    # Exit a parse tree produced by OPLangParser#destructorDecl.
    def exitDestructorDecl(self, ctx:OPLangParser.DestructorDeclContext):
        pass


    # Enter a parse tree produced by OPLangParser#returnType.
    def enterReturnType(self, ctx:OPLangParser.ReturnTypeContext):
        pass

    # Exit a parse tree produced by OPLangParser#returnType.
    def exitReturnType(self, ctx:OPLangParser.ReturnTypeContext):
        pass


    # Enter a parse tree produced by OPLangParser#varType.
    def enterVarType(self, ctx:OPLangParser.VarTypeContext):
        pass

    # Exit a parse tree produced by OPLangParser#varType.
    def exitVarType(self, ctx:OPLangParser.VarTypeContext):
        pass


    # Enter a parse tree produced by OPLangParser#arrayType.
    def enterArrayType(self, ctx:OPLangParser.ArrayTypeContext):
        pass

    # Exit a parse tree produced by OPLangParser#arrayType.
    def exitArrayType(self, ctx:OPLangParser.ArrayTypeContext):
        pass


    # Enter a parse tree produced by OPLangParser#paramList.
    def enterParamList(self, ctx:OPLangParser.ParamListContext):
        pass

    # Exit a parse tree produced by OPLangParser#paramList.
    def exitParamList(self, ctx:OPLangParser.ParamListContext):
        pass


    # Enter a parse tree produced by OPLangParser#param.
    def enterParam(self, ctx:OPLangParser.ParamContext):
        pass

    # Exit a parse tree produced by OPLangParser#param.
    def exitParam(self, ctx:OPLangParser.ParamContext):
        pass


    # Enter a parse tree produced by OPLangParser#idList.
    def enterIdList(self, ctx:OPLangParser.IdListContext):
        pass

    # Exit a parse tree produced by OPLangParser#idList.
    def exitIdList(self, ctx:OPLangParser.IdListContext):
        pass


    # Enter a parse tree produced by OPLangParser#blockStmt.
    def enterBlockStmt(self, ctx:OPLangParser.BlockStmtContext):
        pass

    # Exit a parse tree produced by OPLangParser#blockStmt.
    def exitBlockStmt(self, ctx:OPLangParser.BlockStmtContext):
        pass


    # Enter a parse tree produced by OPLangParser#varDecl.
    def enterVarDecl(self, ctx:OPLangParser.VarDeclContext):
        pass

    # Exit a parse tree produced by OPLangParser#varDecl.
    def exitVarDecl(self, ctx:OPLangParser.VarDeclContext):
        pass


    # Enter a parse tree produced by OPLangParser#varInit.
    def enterVarInit(self, ctx:OPLangParser.VarInitContext):
        pass

    # Exit a parse tree produced by OPLangParser#varInit.
    def exitVarInit(self, ctx:OPLangParser.VarInitContext):
        pass


    # Enter a parse tree produced by OPLangParser#stmt.
    def enterStmt(self, ctx:OPLangParser.StmtContext):
        pass

    # Exit a parse tree produced by OPLangParser#stmt.
    def exitStmt(self, ctx:OPLangParser.StmtContext):
        pass


    # Enter a parse tree produced by OPLangParser#assignStmt.
    def enterAssignStmt(self, ctx:OPLangParser.AssignStmtContext):
        pass

    # Exit a parse tree produced by OPLangParser#assignStmt.
    def exitAssignStmt(self, ctx:OPLangParser.AssignStmtContext):
        pass


    # Enter a parse tree produced by OPLangParser#lhs.
    def enterLhs(self, ctx:OPLangParser.LhsContext):
        pass

    # Exit a parse tree produced by OPLangParser#lhs.
    def exitLhs(self, ctx:OPLangParser.LhsContext):
        pass


    # Enter a parse tree produced by OPLangParser#ifStmt.
    def enterIfStmt(self, ctx:OPLangParser.IfStmtContext):
        pass

    # Exit a parse tree produced by OPLangParser#ifStmt.
    def exitIfStmt(self, ctx:OPLangParser.IfStmtContext):
        pass


    # Enter a parse tree produced by OPLangParser#forStmt.
    def enterForStmt(self, ctx:OPLangParser.ForStmtContext):
        pass

    # Exit a parse tree produced by OPLangParser#forStmt.
    def exitForStmt(self, ctx:OPLangParser.ForStmtContext):
        pass


    # Enter a parse tree produced by OPLangParser#breakStmt.
    def enterBreakStmt(self, ctx:OPLangParser.BreakStmtContext):
        pass

    # Exit a parse tree produced by OPLangParser#breakStmt.
    def exitBreakStmt(self, ctx:OPLangParser.BreakStmtContext):
        pass


    # Enter a parse tree produced by OPLangParser#continueStmt.
    def enterContinueStmt(self, ctx:OPLangParser.ContinueStmtContext):
        pass

    # Exit a parse tree produced by OPLangParser#continueStmt.
    def exitContinueStmt(self, ctx:OPLangParser.ContinueStmtContext):
        pass


    # Enter a parse tree produced by OPLangParser#returnStmt.
    def enterReturnStmt(self, ctx:OPLangParser.ReturnStmtContext):
        pass

    # Exit a parse tree produced by OPLangParser#returnStmt.
    def exitReturnStmt(self, ctx:OPLangParser.ReturnStmtContext):
        pass


    # Enter a parse tree produced by OPLangParser#methodInvokeStmt.
    def enterMethodInvokeStmt(self, ctx:OPLangParser.MethodInvokeStmtContext):
        pass

    # Exit a parse tree produced by OPLangParser#methodInvokeStmt.
    def exitMethodInvokeStmt(self, ctx:OPLangParser.MethodInvokeStmtContext):
        pass


    # Enter a parse tree produced by OPLangParser#expr.
    def enterExpr(self, ctx:OPLangParser.ExprContext):
        pass

    # Exit a parse tree produced by OPLangParser#expr.
    def exitExpr(self, ctx:OPLangParser.ExprContext):
        pass


    # Enter a parse tree produced by OPLangParser#relExpr.
    def enterRelExpr(self, ctx:OPLangParser.RelExprContext):
        pass

    # Exit a parse tree produced by OPLangParser#relExpr.
    def exitRelExpr(self, ctx:OPLangParser.RelExprContext):
        pass


    # Enter a parse tree produced by OPLangParser#eqExpr.
    def enterEqExpr(self, ctx:OPLangParser.EqExprContext):
        pass

    # Exit a parse tree produced by OPLangParser#eqExpr.
    def exitEqExpr(self, ctx:OPLangParser.EqExprContext):
        pass


    # Enter a parse tree produced by OPLangParser#andOrExpr.
    def enterAndOrExpr(self, ctx:OPLangParser.AndOrExprContext):
        pass

    # Exit a parse tree produced by OPLangParser#andOrExpr.
    def exitAndOrExpr(self, ctx:OPLangParser.AndOrExprContext):
        pass


    # Enter a parse tree produced by OPLangParser#addExpr.
    def enterAddExpr(self, ctx:OPLangParser.AddExprContext):
        pass

    # Exit a parse tree produced by OPLangParser#addExpr.
    def exitAddExpr(self, ctx:OPLangParser.AddExprContext):
        pass


    # Enter a parse tree produced by OPLangParser#mulExpr.
    def enterMulExpr(self, ctx:OPLangParser.MulExprContext):
        pass

    # Exit a parse tree produced by OPLangParser#mulExpr.
    def exitMulExpr(self, ctx:OPLangParser.MulExprContext):
        pass


    # Enter a parse tree produced by OPLangParser#concatExpr.
    def enterConcatExpr(self, ctx:OPLangParser.ConcatExprContext):
        pass

    # Exit a parse tree produced by OPLangParser#concatExpr.
    def exitConcatExpr(self, ctx:OPLangParser.ConcatExprContext):
        pass


    # Enter a parse tree produced by OPLangParser#unaryNot.
    def enterUnaryNot(self, ctx:OPLangParser.UnaryNotContext):
        pass

    # Exit a parse tree produced by OPLangParser#unaryNot.
    def exitUnaryNot(self, ctx:OPLangParser.UnaryNotContext):
        pass


    # Enter a parse tree produced by OPLangParser#unarySign.
    def enterUnarySign(self, ctx:OPLangParser.UnarySignContext):
        pass

    # Exit a parse tree produced by OPLangParser#unarySign.
    def exitUnarySign(self, ctx:OPLangParser.UnarySignContext):
        pass


    # Enter a parse tree produced by OPLangParser#postfixExpr.
    def enterPostfixExpr(self, ctx:OPLangParser.PostfixExprContext):
        pass

    # Exit a parse tree produced by OPLangParser#postfixExpr.
    def exitPostfixExpr(self, ctx:OPLangParser.PostfixExprContext):
        pass


    # Enter a parse tree produced by OPLangParser#primary.
    def enterPrimary(self, ctx:OPLangParser.PrimaryContext):
        pass

    # Exit a parse tree produced by OPLangParser#primary.
    def exitPrimary(self, ctx:OPLangParser.PrimaryContext):
        pass


    # Enter a parse tree produced by OPLangParser#argList.
    def enterArgList(self, ctx:OPLangParser.ArgListContext):
        pass

    # Exit a parse tree produced by OPLangParser#argList.
    def exitArgList(self, ctx:OPLangParser.ArgListContext):
        pass


    # Enter a parse tree produced by OPLangParser#literalNoArray.
    def enterLiteralNoArray(self, ctx:OPLangParser.LiteralNoArrayContext):
        pass

    # Exit a parse tree produced by OPLangParser#literalNoArray.
    def exitLiteralNoArray(self, ctx:OPLangParser.LiteralNoArrayContext):
        pass


    # Enter a parse tree produced by OPLangParser#arrayLit.
    def enterArrayLit(self, ctx:OPLangParser.ArrayLitContext):
        pass

    # Exit a parse tree produced by OPLangParser#arrayLit.
    def exitArrayLit(self, ctx:OPLangParser.ArrayLitContext):
        pass


    # Enter a parse tree produced by OPLangParser#literal.
    def enterLiteral(self, ctx:OPLangParser.LiteralContext):
        pass

    # Exit a parse tree produced by OPLangParser#literal.
    def exitLiteral(self, ctx:OPLangParser.LiteralContext):
        pass



del OPLangParser