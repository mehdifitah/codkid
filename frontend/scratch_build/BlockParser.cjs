"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.BlockParser = void 0;
class BlockParser {
    static parseWorkspace(workspace) {
        const topBlocks = workspace.getTopBlocks(true);
        const commands = [];
        for (const block of topBlocks) {
            commands.push(...this.parseBlock(block));
        }
        return commands;
    }
    static parseBlock(block) {
        const commands = [];
        let currentBlock = block;
        while (currentBlock) {
            if (currentBlock.type === 'codekid_move') {
                commands.push({ type: 'MOVE' });
            }
            else if (currentBlock.type === 'codekid_turn') {
                const dir = currentBlock.getFieldValue('DIRECTION');
                commands.push({ type: `TURN_${dir}` });
            }
            else if (currentBlock.type === 'codekid_repeat') {
                const times = Number(currentBlock.getFieldValue('TIMES'));
                const doBlock = currentBlock.getInputTargetBlock('DO');
                const doCommands = doBlock ? this.parseBlock(doBlock) : [];
                commands.push({
                    type: 'REPEAT',
                    times: times,
                    body: doCommands
                });
            }
            else if (currentBlock.type === 'codekid_if') {
                const doBlock = currentBlock.getInputTargetBlock('DO');
                const doCommands = doBlock ? this.parseBlock(doBlock) : [];
                commands.push({
                    type: 'IF_CLEAR',
                    body: doCommands
                });
            }
            currentBlock = currentBlock.getNextBlock();
        }
        return commands;
    }
}
exports.BlockParser = BlockParser;
