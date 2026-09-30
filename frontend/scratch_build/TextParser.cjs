"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.TextParser = exports.ParseError = void 0;
class ParseError extends Error {
    constructor(message, line) {
        super(message);
        this.line = line;
        this.name = 'ParseError';
    }
}
exports.ParseError = ParseError;
class TextParser {
    constructor() {
        this.tokens = [];
        this.current = 0;
    }
    parse(code) {
        this.tokens = this.tokenize(code);
        this.current = 0;
        const commands = [];
        while (!this.isAtEnd()) {
            commands.push(this.parseStatement());
        }
        return commands;
    }
    tokenize(code) {
        const tokens = [];
        const lines = code.split('\n');
        for (let i = 0; i < lines.length; i++) {
            let line = lines[i];
            let cursor = 0;
            const lineNum = i + 1;
            // Remove comments
            const commentIdx = line.indexOf('//');
            if (commentIdx !== -1)
                line = line.substring(0, commentIdx);
            while (cursor < line.length) {
                const char = line[cursor];
                if (/\s/.test(char)) {
                    cursor++;
                    continue;
                }
                if (/[a-zA-Z_]/.test(char)) {
                    let start = cursor;
                    while (cursor < line.length && /[a-zA-Z0-9_]/.test(line[cursor]))
                        cursor++;
                    tokens.push({ type: 'IDENTIFIER', value: line.substring(start, cursor), line: lineNum });
                    continue;
                }
                if (/[0-9]/.test(char)) {
                    let start = cursor;
                    while (cursor < line.length && /[0-9]/.test(line[cursor]))
                        cursor++;
                    tokens.push({ type: 'NUMBER', value: line.substring(start, cursor), line: lineNum });
                    continue;
                }
                if (char === '(') {
                    tokens.push({ type: 'LPAREN', value: '(', line: lineNum });
                    cursor++;
                    continue;
                }
                if (char === ')') {
                    tokens.push({ type: 'RPAREN', value: ')', line: lineNum });
                    cursor++;
                    continue;
                }
                if (char === '{') {
                    tokens.push({ type: 'LBRACE', value: '{', line: lineNum });
                    cursor++;
                    continue;
                }
                if (char === '}') {
                    tokens.push({ type: 'RBRACE', value: '}', line: lineNum });
                    cursor++;
                    continue;
                }
                if (char === '+' && line[cursor + 1] === '+') {
                    tokens.push({ type: 'INCREMENT', value: '++', line: lineNum });
                    cursor += 2;
                    continue;
                }
                if (char === '-' && line[cursor + 1] === '-') {
                    tokens.push({ type: 'DECREMENT', value: '--', line: lineNum });
                    cursor += 2;
                    continue;
                }
                if (char === '=' && line[cursor + 1] === '=') {
                    tokens.push({ type: 'OPERATOR', value: '==', line: lineNum });
                    cursor += 2;
                    continue;
                }
                if (char === '>' && line[cursor + 1] === '=') {
                    tokens.push({ type: 'OPERATOR', value: '>=', line: lineNum });
                    cursor += 2;
                    continue;
                }
                if (char === '<' && line[cursor + 1] === '=') {
                    tokens.push({ type: 'OPERATOR', value: '<=', line: lineNum });
                    cursor += 2;
                    continue;
                }
                if (char === '>') {
                    tokens.push({ type: 'OPERATOR', value: '>', line: lineNum });
                    cursor++;
                    continue;
                }
                if (char === '<') {
                    tokens.push({ type: 'OPERATOR', value: '<', line: lineNum });
                    cursor++;
                    continue;
                }
                if (char === '=') {
                    tokens.push({ type: 'ASSIGN', value: '=', line: lineNum });
                    cursor++;
                    continue;
                }
                throw new ParseError(`Unexpected character '${char}'`, lineNum);
            }
        }
        tokens.push({ type: 'EOF', value: '', line: lines.length + 1 });
        return tokens;
    }
    parseStatement() {
        const token = this.peek();
        if (token.type === 'IDENTIFIER') {
            if (token.value === 'repeat')
                return this.parseRepeat();
            if (token.value === 'if')
                return this.parseIf();
            // Lookahead for function call or assignment/increment
            const next = this.peek(1);
            if (next.type === 'LPAREN')
                return this.parseFunctionCall();
            if (next.type === 'ASSIGN')
                return this.parseAssignment();
            if (next.type === 'INCREMENT' || next.type === 'DECREMENT')
                return this.parseUpdate();
            throw new ParseError(`Unexpected identifier '${token.value}'`, token.line);
        }
        throw new ParseError(`Unexpected token '${token.value}'`, token.line);
    }
    parseFunctionCall() {
        const name = this.consume('IDENTIFIER').value;
        this.consume('LPAREN', `Expected '(' after ${name}`);
        // Support arguments if needed in future (e.g., question("..."))
        this.consume('RPAREN', `Expected ')' after ${name} arguments. Did you forget it?`);
        let type = 'UNKNOWN';
        if (name === 'move')
            type = 'MOVE';
        else if (name === 'turnLeft')
            type = 'TURN_LEFT';
        else if (name === 'turnRight')
            type = 'TURN_RIGHT';
        else if (name === 'collect')
            type = 'COLLECT';
        else
            throw new ParseError(`Unknown command '${name}()'`, this.previous().line);
        return { type, sourceLine: this.previous().line };
    }
    parseRepeat() {
        const line = this.consume('IDENTIFIER').line; // consume 'repeat'
        this.consume('LPAREN', "Expected '(' after 'repeat'");
        const timesToken = this.consume('NUMBER', "Expected a number inside repeat()");
        const times = parseInt(timesToken.value, 10);
        this.consume('RPAREN', "Expected ')' after repeat number");
        this.consume('LBRACE', "Expected '{' to start repeat block");
        const body = [];
        while (!this.check('RBRACE') && !this.isAtEnd()) {
            body.push(this.parseStatement());
        }
        this.consume('RBRACE', "Expected '}' to close repeat block");
        return { type: 'REPEAT', times, body, sourceLine: line };
    }
    parseIf() {
        const line = this.consume('IDENTIFIER').line; // consume 'if'
        this.consume('LPAREN', "Expected '(' after 'if'");
        // Parse condition
        const leftToken = this.consume('IDENTIFIER', "Expected condition variable");
        let condition = { left: leftToken.value, operator: '', right: '' };
        if (this.match('OPERATOR')) {
            condition.operator = this.previous().value;
            if (this.match('NUMBER'))
                condition.right = this.previous().value;
            else if (this.match('IDENTIFIER'))
                condition.right = this.previous().value;
            else
                throw new ParseError("Expected number or variable after operator", leftToken.line);
        }
        else {
            condition.operator = 'TRUTHY';
        }
        this.consume('RPAREN', "Expected ')' after condition");
        this.consume('LBRACE', "Expected '{' to start if block");
        const body = [];
        while (!this.check('RBRACE') && !this.isAtEnd()) {
            body.push(this.parseStatement());
        }
        this.consume('RBRACE', "Expected '}' to close if block");
        let elseBody = [];
        if (this.match('IDENTIFIER')) {
            if (this.previous().value === 'else') {
                this.consume('LBRACE', "Expected '{' after else");
                while (!this.check('RBRACE') && !this.isAtEnd()) {
                    elseBody.push(this.parseStatement());
                }
                this.consume('RBRACE', "Expected '}' to close else block");
            }
            else {
                this.current--; // backtrack
            }
        }
        return { type: 'IF', condition, body, elseBody, sourceLine: line };
    }
    parseAssignment() {
        const variable = this.consume('IDENTIFIER').value;
        const line = this.previous().line;
        this.consume('ASSIGN');
        const valueToken = this.consume('NUMBER', "Expected a number to assign");
        return { type: 'SET_VARIABLE', variable, value: parseInt(valueToken.value, 10), sourceLine: line };
    }
    parseUpdate() {
        const variable = this.consume('IDENTIFIER').value;
        const line = this.previous().line;
        if (this.match('INCREMENT')) {
            return { type: 'INCREMENT', variable, sourceLine: line };
        }
        if (this.match('DECREMENT')) {
            return { type: 'DECREMENT', variable, sourceLine: line };
        }
        throw new ParseError("Expected ++ or --", line);
    }
    // --- Helpers ---
    match(type) {
        if (this.check(type)) {
            this.advance();
            return true;
        }
        return false;
    }
    consume(type, message) {
        if (this.check(type))
            return this.advance();
        throw new ParseError(message || `Expected ${type}`, this.peek().line);
    }
    check(type) {
        if (this.isAtEnd())
            return false;
        return this.peek().type === type;
    }
    advance() {
        if (!this.isAtEnd())
            this.current++;
        return this.previous();
    }
    isAtEnd() {
        return this.peek().type === 'EOF';
    }
    peek(offset = 0) {
        const idx = Math.min(this.current + offset, this.tokens.length - 1);
        return this.tokens[idx];
    }
    previous() {
        return this.tokens[this.current - 1];
    }
}
exports.TextParser = TextParser;
