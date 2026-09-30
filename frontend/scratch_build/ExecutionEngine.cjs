"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.ExecutionEngine = void 0;
const types_1 = require("./types");
class ExecutionEngine {
    constructor(world) {
        this.stack = [];
        this.stepRecords = [];
        this.events = [];
        this.maxSteps = 1000;
        this.world = world;
        this.initialState = {
            position: Object.assign({}, world.playerStart),
            direction: world.playerStartDirection,
            step: 0,
            status: 'READY',
            variables: {},
            collectiblesCollected: 0
        };
        this.currentState = JSON.parse(JSON.stringify(this.initialState));
    }
    loadProgram(commands) {
        this.reset();
        if (commands.length > 0) {
            this.stack = [{ commands, pc: 0 }];
        }
    }
    reset() {
        this.currentState = JSON.parse(JSON.stringify(this.initialState));
        this.stepRecords = [];
        this.events = [];
        this.stack = [];
    }
    emitEvent(type, message, line, details) {
        this.events.push({
            id: Math.random().toString(36).substr(2, 9),
            type,
            message,
            line,
            timestamp: Date.now(),
            details
        });
    }
    step() {
        if (this.currentState.status === 'ERROR' || this.currentState.status === 'SUCCESS' || this.currentState.status === 'FAILED') {
            return null;
        }
        if (this.currentState.step === 0) {
            this.emitEvent('PROGRAM_STARTED', 'Program started');
            this.currentState.status = 'RUNNING';
        }
        // Process stack
        let commandToExecute = null;
        while (this.stack.length > 0 && !commandToExecute) {
            const frame = this.stack[this.stack.length - 1];
            if (frame.pc >= frame.commands.length) {
                if (frame.isLoop && frame.currentIter < frame.maxIter) {
                    frame.currentIter++;
                    frame.pc = 0;
                    this.emitEvent('LOOP_ITERATION', `Loop Iteration ${frame.currentIter} / ${frame.maxIter}`, frame.sourceLine);
                }
                else {
                    this.stack.pop();
                    if (this.stack.length > 0) {
                        this.stack[this.stack.length - 1].pc++;
                    }
                }
                continue;
            }
            commandToExecute = frame.commands[frame.pc];
        }
        if (!commandToExecute) {
            this.checkGoal();
            return null;
        }
        if (this.currentState.step >= this.maxSteps) {
            this.fail('INFINITE_LOOP', 'TOO_MANY_STEPS');
            return null;
        }
        const stateBefore = JSON.parse(JSON.stringify(this.currentState));
        this.currentState.step++;
        this.currentState.activeLine = commandToExecute.sourceLine;
        this.executeCommand(commandToExecute);
        const stepRecord = {
            step: this.currentState.step,
            command: commandToExecute,
            stateBefore,
            stateAfter: JSON.parse(JSON.stringify(this.currentState)),
            events: [...this.events] // clone current events
        };
        this.stepRecords.push(stepRecord);
        return stepRecord;
    }
    executeCommand(command) {
        this.emitEvent('COMMAND_STARTED', `Executing: ${command.type}`, command.sourceLine);
        switch (command.type) {
            case 'MOVE':
                this.moveForward();
                if (this.stack.length > 0)
                    this.stack[this.stack.length - 1].pc++;
                break;
            case 'TURN_LEFT':
                this.turnLeft();
                if (this.stack.length > 0)
                    this.stack[this.stack.length - 1].pc++;
                break;
            case 'TURN_RIGHT':
                this.turnRight();
                if (this.stack.length > 0)
                    this.stack[this.stack.length - 1].pc++;
                break;
            case 'REPEAT':
                const times = command.times || 0;
                if (times > 0) {
                    this.emitEvent('LOOP_ITERATION', `Loop Iteration 1 / ${times}`, command.sourceLine);
                    this.stack.push({
                        commands: command.body || [],
                        pc: 0,
                        isLoop: true,
                        currentIter: 1,
                        maxIter: times,
                        sourceLine: command.sourceLine
                    });
                }
                else {
                    if (this.stack.length > 0)
                        this.stack[this.stack.length - 1].pc++;
                }
                break;
            case 'IF_CLEAR': // Blockly legacy
            case 'IF': // Text parser
                let conditionMet = false;
                if (command.type === 'IF_CLEAR') {
                    conditionMet = this.isPathClear();
                    this.emitEvent('CONDITION_CHECKED', `Condition pathClear evaluated to ${conditionMet}`, command.sourceLine, { result: conditionMet });
                }
                else {
                    conditionMet = this.evaluateCondition(command.condition);
                    this.emitEvent('CONDITION_CHECKED', `Condition ${command.condition.left} ${command.condition.operator} ${command.condition.right} evaluated to ${conditionMet}`, command.sourceLine, { result: conditionMet });
                }
                if (conditionMet) {
                    if (command.body && command.body.length > 0) {
                        this.stack.push({ commands: command.body, pc: 0 });
                    }
                    else {
                        if (this.stack.length > 0)
                            this.stack[this.stack.length - 1].pc++;
                    }
                }
                else {
                    if (command.elseBody && command.elseBody.length > 0) {
                        this.stack.push({ commands: command.elseBody, pc: 0 });
                    }
                    else {
                        if (this.stack.length > 0)
                            this.stack[this.stack.length - 1].pc++;
                    }
                }
                break;
            case 'SET_VARIABLE':
                this.currentState.variables[command.variable] = command.value;
                this.emitEvent('VARIABLE_CHANGED', `${command.variable} set to ${command.value}`, command.sourceLine);
                if (this.stack.length > 0)
                    this.stack[this.stack.length - 1].pc++;
                break;
            case 'INCREMENT':
                this.currentState.variables[command.variable] = (this.currentState.variables[command.variable] || 0) + 1;
                this.emitEvent('VARIABLE_CHANGED', `${command.variable} increased to ${this.currentState.variables[command.variable]}`, command.sourceLine);
                if (this.stack.length > 0)
                    this.stack[this.stack.length - 1].pc++;
                break;
            case 'DECREMENT':
                this.currentState.variables[command.variable] = (this.currentState.variables[command.variable] || 0) - 1;
                this.emitEvent('VARIABLE_CHANGED', `${command.variable} decreased to ${this.currentState.variables[command.variable]}`, command.sourceLine);
                if (this.stack.length > 0)
                    this.stack[this.stack.length - 1].pc++;
                break;
            case 'COLLECT':
                if (this.world.collectibles) {
                    const idx = this.world.collectibles.findIndex(c => c.x === this.currentState.position.x && c.y === this.currentState.position.y);
                    if (idx !== -1) {
                        this.currentState.collectiblesCollected++;
                        this.world.collectibles.splice(idx, 1);
                        this.emitEvent('COLLECTIBLE_COLLECTED', 'Collected an item!', command.sourceLine);
                    }
                }
                if (this.stack.length > 0)
                    this.stack[this.stack.length - 1].pc++;
                break;
            default:
                this.fail(`Unknown command: ${command.type}`, 'INVALID_COMMAND');
        }
    }
    evaluateCondition(condition) {
        if (!condition)
            return false;
        let leftVal = 0;
        if (condition.left === 'pathClear')
            return this.isPathClear();
        if (this.currentState.variables[condition.left] !== undefined) {
            leftVal = this.currentState.variables[condition.left];
        }
        else {
            leftVal = parseInt(condition.left) || 0;
        }
        let rightVal = parseInt(condition.right) || 0;
        switch (condition.operator) {
            case '==': return leftVal === rightVal;
            case '>': return leftVal > rightVal;
            case '<': return leftVal < rightVal;
            case '>=': return leftVal >= rightVal;
            case '<=': return leftVal <= rightVal;
            case 'TRUTHY': return leftVal > 0;
            default: return false;
        }
    }
    moveForward() {
        let { x, y } = this.currentState.position;
        switch (this.currentState.direction) {
            case 'NORTH':
                y -= 1;
                break;
            case 'SOUTH':
                y += 1;
                break;
            case 'EAST':
                x += 1;
                break;
            case 'WEST':
                x -= 1;
                break;
        }
        if (x < 0 || x >= this.world.width || y < 0 || y >= this.world.height) {
            this.fail('Moved out of bounds', 'OUT_OF_BOUNDS');
            return;
        }
        if (this.world.obstacles.some(o => o.x === x && o.y === y)) {
            this.fail('Hit an obstacle', 'OBSTACLE_COLLISION');
            return;
        }
        this.currentState.position = { x, y };
    }
    isPathClear() {
        let { x, y } = this.currentState.position;
        switch (this.currentState.direction) {
            case 'NORTH':
                y -= 1;
                break;
            case 'SOUTH':
                y += 1;
                break;
            case 'EAST':
                x += 1;
                break;
            case 'WEST':
                x -= 1;
                break;
        }
        if (x < 0 || x >= this.world.width || y < 0 || y >= this.world.height)
            return false;
        if (this.world.obstacles.some(o => o.x === x && o.y === y))
            return false;
        return true;
    }
    turnLeft() {
        const dirs = ['NORTH', 'WEST', 'SOUTH', 'EAST'];
        const idx = dirs.indexOf(this.currentState.direction);
        this.currentState.direction = dirs[(idx + 1) % 4];
    }
    turnRight() {
        const dirs = ['NORTH', 'EAST', 'SOUTH', 'WEST'];
        const idx = dirs.indexOf(this.currentState.direction);
        this.currentState.direction = dirs[(idx + 1) % 4];
    }
    checkGoal() {
        const { x, y } = this.currentState.position;
        const { target } = this.world;
        if (x === target.x && y === target.y) {
            this.currentState.status = 'SUCCESS';
            this.emitEvent('PROGRAM_COMPLETED', 'Mission Accomplished! Target reached.');
        }
        else {
            this.currentState.status = 'FAILED';
            this.emitEvent('PROGRAM_COMPLETED', 'Program finished but did not reach target.');
        }
    }
    fail(realMsg, friendlyCode) {
        this.currentState.status = 'ERROR';
        this.currentState.errorMessage = realMsg;
        this.currentState.friendlyError = types_1.ErrorMessages[friendlyCode] || friendlyCode;
        this.emitEvent('ERROR', this.currentState.friendlyError);
    }
}
exports.ExecutionEngine = ExecutionEngine;
