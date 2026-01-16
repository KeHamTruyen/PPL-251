"""
AST Generation module for OPLang programming language.
This module contains the ASTGeneration class that converts parse trees
into Abstract Syntax Trees using the visitor pattern.
"""

from functools import reduce
from build.OPLangVisitor import OPLangVisitor
from build.OPLangParser import OPLangParser
from src.utils.nodes import *


class ASTGeneration(OPLangVisitor):
    """AST Generation visitor that converts ANTLR parse trees to AST nodes.
    Updated to align with nodes.py after removal of Static* nodes and the
    change that MethodInvocationStatement now directly wraps a PostfixExpression.
    """

    # --------------------------- Program & Classes --------------------------- #
    def visitProgram(self, ctx: OPLangParser.ProgramContext):
        class_decls = [self.visit(c) for c in ctx.classDecl()]
        return Program(class_decls)

    def visitClassDecl(self, ctx: OPLangParser.ClassDeclContext):
        name = ctx.ID(0).getText()
        superclass = ctx.ID(1).getText() if ctx.EXTENDS() else None
        members = [self.visit(m) for m in ctx.memberDecl()]
        return ClassDecl(name, superclass, members)

    # --------------------------- Attributes --------------------------------- #
    def visitAttributeDecl(self, ctx: OPLangParser.AttributeDeclContext):
        is_static = ctx.STATIC() is not None or any(
            t.getText() == 'static' for t in ctx.getTokens(OPLangParser.STATIC)
        )
        is_final = ctx.FINAL() is not None or any(
            t.getText() == 'final' for t in ctx.getTokens(OPLangParser.FINAL)
        )
        base_type = self.visit(ctx.varType())
        attr_type = ReferenceType(base_type) if ctx.AMPERSAND() else base_type
        attributes = []
        for a in ctx.attrInit():
            name = a.ID().getText()
            init_value = self.visit(a.expr()) if a.expr() else None
            attributes.append(Attribute(name, init_value))
        return AttributeDecl(is_static, is_final, attr_type, attributes)

    # --------------------------- Methods/ctors/dtors ------------------------ #
    def visitMethodDecl(self, ctx: OPLangParser.MethodDeclContext):
        is_static = ctx.STATIC() is not None
        return_type = self.visit(ctx.returnType())
        name = ctx.ID().getText()
        params = self.visit(ctx.paramList()) if ctx.paramList() else []
        body = self.visit(ctx.blockStmt())
        return MethodDecl(is_static, return_type, name, params, body)

    def visitConstructorDecl(self, ctx: OPLangParser.ConstructorDeclContext):
        name = ctx.ID().getText()
        params = self.visit(ctx.paramList()) if ctx.paramList() else []
        body = self.visit(ctx.blockStmt())
        return ConstructorDecl(name, params, body)

    def visitDestructorDecl(self, ctx: OPLangParser.DestructorDeclContext):
        name = ctx.ID().getText()
        body = self.visit(ctx.blockStmt())
        return DestructorDecl(name, body)

    # --------------------------- Types -------------------------------------- #
    def visitReturnType(self, ctx: OPLangParser.ReturnTypeContext):
        if ctx.VOID():
            return PrimitiveType('void')
        base = self.visit(ctx.varType())
        return ReferenceType(base) if ctx.AMPERSAND() else base

    def visitVarType(self, ctx: OPLangParser.VarTypeContext):
        if ctx.arrayType():
            return self.visit(ctx.arrayType())
        if ctx.INT():
            return PrimitiveType('int')
        if ctx.FLOAT():
            return PrimitiveType('float')
        if ctx.BOOLEAN():
            return PrimitiveType('boolean')
        if ctx.STRING():
            return PrimitiveType('string')
        return ClassType(ctx.ID().getText())

    def visitArrayType(self, ctx: OPLangParser.ArrayTypeContext):
        if ctx.INT():
            elem = PrimitiveType('int')
        elif ctx.FLOAT():
            elem = PrimitiveType('float')
        elif ctx.BOOLEAN():
            elem = PrimitiveType('boolean')
        elif ctx.STRING():
            elem = PrimitiveType('string')
        else:
            elem = ClassType(ctx.ID().getText())
        size = int(ctx.INTLIT().getText())
        return ArrayType(elem, size)

    def visitParamList(self, ctx: OPLangParser.ParamListContext):
        result = []
        for p in ctx.param():
            got = self.visit(p)
            result.extend(got if isinstance(got, list) else [got])
        return result

    def visitParam(self, ctx: OPLangParser.ParamContext):
        base = self.visit(ctx.varType())
        ptype = ReferenceType(base) if ctx.AMPERSAND() else base
        names = [tok.getText() for tok in ctx.idList().ID()]
        return [Parameter(ptype, n) for n in names]

    # --------------------------- Statements --------------------------------- #
    def visitBlockStmt(self, ctx: OPLangParser.BlockStmtContext):
        var_decls, stmts = [], []
        for child in ctx.children[1:-1]:  # skip LB and RB
            if hasattr(child, 'getRuleIndex'):
                ridx = child.getRuleIndex()
                if ridx == OPLangParser.RULE_varDecl:
                    var_decls.append(self.visit(child))
                elif ridx == OPLangParser.RULE_stmt:
                    s = self.visit(child)
                    if s:
                        stmts.append(s)
        return BlockStatement(var_decls, stmts)

    def visitVarDecl(self, ctx: OPLangParser.VarDeclContext):
        is_final = ctx.FINAL() is not None
        base = self.visit(ctx.varType())
        if ctx.AMPERSAND():
            vtype = ReferenceType(base)
            vars_ = []
            for r in ctx.refInitMust():
                vars_.append(Variable(r.ID().getText(), self.visit(r.expr())))
        else:
            vtype = base
            vars_ = []
            for v in ctx.varInit():
                init = self.visit(v.expr()) if v.expr() else None
                vars_.append(Variable(v.ID().getText(), init))
        return VariableDecl(is_final, vtype, vars_)

    def visitAssignStmt(self, ctx: OPLangParser.AssignStmtContext):
        return AssignmentStatement(self.visit(ctx.lhs()), self.visit(ctx.expr()))

    def visitLhs(self, ctx: OPLangParser.LhsContext):
        if ctx.ID() and not ctx.postfixExpr():
            return IdLHS(ctx.ID().getText())
        pfx = self.visit(ctx.postfixExpr())
        if ctx.DOT():
            name = ctx.ID().getText()
            if isinstance(pfx, PostfixExpression):
                return PostfixLHS(PostfixExpression(pfx.primary, pfx.postfix_ops + [MemberAccess(name)]))
            return PostfixLHS(PostfixExpression(pfx, [MemberAccess(name)]))
        else:
            idx = self.visit(ctx.expr())
            if isinstance(pfx, PostfixExpression):
                return PostfixLHS(PostfixExpression(pfx.primary, pfx.postfix_ops + [ArrayAccess(idx)]))
            return PostfixLHS(PostfixExpression(pfx, [ArrayAccess(idx)]))

    def visitIfStmt(self, ctx: OPLangParser.IfStmtContext):
        cond = self.visit(ctx.expr())
        then = self.visit(ctx.stmt(0))
        els = self.visit(ctx.stmt(1)) if ctx.ELSE() else None
        return IfStatement(cond, then, els)

    def visitForStmt(self, ctx: OPLangParser.ForStmtContext):
        var = ctx.ID().getText()
        start = self.visit(ctx.expr(0))
        end = self.visit(ctx.expr(1))
        direction = 'to' if ctx.TO() else 'downto'
        body = self.visit(ctx.stmt())
        return ForStatement(var, start, direction, end, body)

    def visitBreakStmt(self, ctx: OPLangParser.BreakStmtContext):
        return BreakStatement()

    def visitContinueStmt(self, ctx: OPLangParser.ContinueStmtContext):
        return ContinueStatement()

    def visitReturnStmt(self, ctx: OPLangParser.ReturnStmtContext):
        return ReturnStatement(self.visit(ctx.expr()))

    def visitMethodInvokeStmt(self, ctx: OPLangParser.MethodInvokeStmtContext):
        # Build a PostfixExpression for the entire chain ending with a method call,
        # then wrap it into MethodInvocationStatement directly per updated nodes.py
        primary = self.visit(ctx.primary())
        ops: list[PostfixOp] = []
        children = list(ctx.children[1:-1])  # skip primary and semicolon
        i = 0
        while i < len(children):
            tok = children[i]
            text = tok.getText() if hasattr(tok, 'getText') else str(tok)
            if text == '[':
                idx = self.visit(children[i + 1])
                ops.append(ArrayAccess(idx))
                i += 3
            elif text == '.':
                name = children[i + 1].getText()
                if i + 2 < len(children) and children[i + 2].getText() == '(':
                    # method call
                    if i + 3 < len(children) and hasattr(children[i + 3], 'getRuleIndex'):
                        args_ctx = children[i + 3]
                        args = [self.visit(e) for e in args_ctx.expr()]
                        i += 5
                    else:
                        args = []
                        i += 4
                    ops.append(MethodCall(name, args))
                else:
                    ops.append(MemberAccess(name))
                    i += 2
            else:
                i += 1
        postfix = PostfixExpression(primary, ops)
        return MethodInvocationStatement(postfix)

    # --------------------------- Expressions -------------------------------- #
    def visitExpr(self, ctx: OPLangParser.ExprContext):
        return self.visit(ctx.relExpr())

    def visitRelExpr(self, ctx: OPLangParser.RelExprContext):
        if len(ctx.eqExpr()) == 1:
            return self.visit(ctx.eqExpr(0))
        left = self.visit(ctx.eqExpr(0))
        right = self.visit(ctx.eqExpr(1))
        for child in ctx.children:
            if hasattr(child, 'symbol'):
                op = child.getText()
                if op in ['<', '<=', '>', '>=']:
                    return BinaryOp(left, op, right)
        return left

    def visitEqExpr(self, ctx: OPLangParser.EqExprContext):
        if len(ctx.andOrExpr()) == 1:
            return self.visit(ctx.andOrExpr(0))
        left = self.visit(ctx.andOrExpr(0))
        right = self.visit(ctx.andOrExpr(1))
        for child in ctx.children:
            if hasattr(child, 'symbol'):
                op = child.getText()
                if op in ['==', '!=']:
                    return BinaryOp(left, op, right)
        return left

    def visitAndOrExpr(self, ctx: OPLangParser.AndOrExprContext):
        if ctx.andOrExpr():
            left = self.visit(ctx.andOrExpr())
            right = self.visit(ctx.addExpr())
            op = '&&' if ctx.AND() else '||'
            return BinaryOp(left, op, right)
        return self.visit(ctx.addExpr())

    def visitAddExpr(self, ctx: OPLangParser.AddExprContext):
        if ctx.addExpr():
            left = self.visit(ctx.addExpr())
            right = self.visit(ctx.mulExpr())
            op = '+' if ctx.ADD() else '-'
            return BinaryOp(left, op, right)
        return self.visit(ctx.mulExpr())

    def visitMulExpr(self, ctx: OPLangParser.MulExprContext):
        if ctx.mulExpr():
            left = self.visit(ctx.mulExpr())
            right = self.visit(ctx.concatExpr())
            if ctx.MUL():
                op = '*'
            elif ctx.DIV():
                op = '/'
            elif ctx.INTDIV():
                op = '\\'
            else:
                op = '%'
            return BinaryOp(left, op, right)
        return self.visit(ctx.concatExpr())

    def visitConcatExpr(self, ctx: OPLangParser.ConcatExprContext):
        if ctx.concatExpr():
            left = self.visit(ctx.concatExpr())
            right = self.visit(ctx.unaryNot())
            return BinaryOp(left, '^', right)
        return self.visit(ctx.unaryNot())

    def visitUnaryNot(self, ctx: OPLangParser.UnaryNotContext):
        if ctx.NOT():
            return UnaryOp('!', self.visit(ctx.unaryNot()))
        return self.visit(ctx.unarySign())

    def visitUnarySign(self, ctx: OPLangParser.UnarySignContext):
        if ctx.unarySign():
            op = '+' if ctx.ADD() else '-'
            return UnaryOp(op, self.visit(ctx.unarySign()))
        return self.visit(ctx.postfixExpr())

    def visitPostfixExpr(self, ctx: OPLangParser.PostfixExprContext):
        primary = self.visit(ctx.primary())
        ops: list[PostfixOp] = []
        children = list(ctx.children[1:])
        i = 0
        while i < len(children):
            child = children[i]
            text = child.getText() if hasattr(child, 'getText') else str(child)
            if text == '[':
                idx = self.visit(children[i + 1])
                ops.append(ArrayAccess(idx))
                i += 3
            elif text == '.':
                name = children[i + 1].getText()
                if i + 2 < len(children) and children[i + 2].getText() == '(':
                    if i + 3 < len(children) and hasattr(children[i + 3], 'getRuleIndex'):
                        args = [self.visit(e) for e in children[i + 3].expr()]
                        i += 5
                    else:
                        args = []
                        i += 4
                    ops.append(MethodCall(name, args))
                else:
                    ops.append(MemberAccess(name))
                    i += 2
            else:
                i += 1
        return PostfixExpression(primary, ops) if ops else primary

    def visitPrimary(self, ctx: OPLangParser.PrimaryContext):
        if ctx.expr():
            return ParenthesizedExpression(self.visit(ctx.expr()))
        if ctx.NEW():
            class_name = ctx.ID().getText()
            args = [self.visit(e) for e in ctx.argList().expr()] if ctx.argList() else []
            return ObjectCreation(class_name, args)
        if ctx.ID():
            return Identifier(ctx.ID().getText())
        if ctx.THIS():
            return ThisExpression()
        return self.visit(ctx.literal())

    # --------------------------- Literals ----------------------------------- #
    def visitLiteral(self, ctx: OPLangParser.LiteralContext):
        return self.visit(ctx.arrayLit()) if ctx.arrayLit() else self.visit(ctx.literalNoArray())

    def visitLiteralNoArray(self, ctx: OPLangParser.LiteralNoArrayContext):
        if ctx.INTLIT():
            return IntLiteral(int(ctx.INTLIT().getText()))
        if ctx.FLOATLIT():
            return FloatLiteral(float(ctx.FLOATLIT().getText()))
        if ctx.BOOLLIT():
            return BoolLiteral(ctx.BOOLLIT().getText() == 'true')
        if ctx.STRINGLIT():
            return StringLiteral(ctx.STRINGLIT().getText())
        return NilLiteral()

    def visitArrayLit(self, ctx: OPLangParser.ArrayLitContext):
        return ArrayLiteral([self.visit(e) for e in ctx.literalNoArray()])
