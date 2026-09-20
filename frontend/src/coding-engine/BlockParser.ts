import * as Blockly from 'blockly/core'

export type Command = {
  type: string;
  [key: string]: any;
}

export class BlockParser {
  public static parseWorkspace(workspace: Blockly.WorkspaceSvg): Command[] {
    const topBlocks = workspace.getTopBlocks(true)
    const commands: Command[] = []

    for (const block of topBlocks) {
      commands.push(...this.parseBlock(block))
    }

    return commands
  }

  private static parseBlock(block: Blockly.Block): Command[] {
    const commands: Command[] = []
    let currentBlock: Blockly.Block | null = block

    while (currentBlock) {
      if (currentBlock.type === 'codekid_move') {
        commands.push({ type: 'MOVE' })
      } 
      else if (currentBlock.type === 'codekid_turn') {
        const dir = currentBlock.getFieldValue('DIRECTION')
        commands.push({ type: `TURN_${dir}` })
      } 
      else if (currentBlock.type === 'codekid_repeat') {
        const times = Number(currentBlock.getFieldValue('TIMES'))
        const doBlock = currentBlock.getInputTargetBlock('DO')
        const doCommands = doBlock ? this.parseBlock(doBlock) : []
        
        commands.push({
          type: 'REPEAT',
          times: times,
          body: doCommands
        })
      }
      else if (currentBlock.type === 'codekid_if') {
        const doBlock = currentBlock.getInputTargetBlock('DO')
        const doCommands = doBlock ? this.parseBlock(doBlock) : []
        
        commands.push({
          type: 'IF_CLEAR',
          body: doCommands
        })
      }

      currentBlock = currentBlock.getNextBlock()
    }

    return commands
  }
}
