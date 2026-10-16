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
            else if (currentBlock.type === 'codekid_if_else') {
        const doBlock = currentBlock.getInputTargetBlock('DO')
        const elseBlock = currentBlock.getInputTargetBlock('ELSE')
        const doCommands = doBlock ? this.parseBlock(doBlock) : []
        const elseCommands = elseBlock ? this.parseBlock(elseBlock) : []
        
        commands.push({
          type: 'IF_CLEAR',
          body: doCommands,
          elseBody: elseCommands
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
            else if (currentBlock.type === 'codekid_draw_move') {
        commands.push({ type: 'MOVE', distance: Number(currentBlock.getFieldValue('DISTANCE')) })
      }
      else if (currentBlock.type === 'codekid_draw_turn') {
        const dir = currentBlock.getFieldValue('DIRECTION')
        commands.push({ type: `TURN_${dir}`, angle: Number(currentBlock.getFieldValue('ANGLE')) })
      }
      else if (currentBlock.type === 'codekid_pen_down') {
        commands.push({ type: 'PEN_DOWN' })
      }
      else if (currentBlock.type === 'codekid_pen_up') {
        commands.push({ type: 'PEN_UP' })
      }
              else if (currentBlock.type === 'codekid_show') {
          commands.push({ type: 'SHOW_CHARACTER', character: currentBlock.getFieldValue('CHARACTER') })
        }
        else if (currentBlock.type === 'codekid_hide') {
          commands.push({ type: 'HIDE_CHARACTER', character: currentBlock.getFieldValue('CHARACTER') })
        }
        else if (currentBlock.type === 'codekid_say_character') {
          commands.push({ type: 'SAY', character: currentBlock.getFieldValue('CHARACTER'), message: currentBlock.getFieldValue('MESSAGE') })
        }
        else if (currentBlock.type === 'codekid_wait') {
          commands.push({ type: 'WAIT', seconds: Number(currentBlock.getFieldValue('SECONDS')) })
        }
        else if (currentBlock.type === 'codekid_ask') {
          commands.push({ type: 'ASK', question: currentBlock.getFieldValue('QUESTION'), options: [currentBlock.getFieldValue('OPT1'), currentBlock.getFieldValue('OPT2')], variable: currentBlock.getFieldValue('VAR') })
        }
                else if (currentBlock.type === 'codekid_move_object') {
          commands.push({ type: 'MOVE_OBJECT', id: currentBlock.getFieldValue('OBJECT'), dx: Number(currentBlock.getFieldValue('DX')), dy: Number(currentBlock.getFieldValue('DY')) })
        }
        else if (currentBlock.type === 'codekid_show_object') {
          commands.push({ type: 'SHOW_OBJECT', id: currentBlock.getFieldValue('OBJECT') })
        }
        else if (currentBlock.type === 'codekid_hide_object') {
          commands.push({ type: 'HIDE_OBJECT', id: currentBlock.getFieldValue('OBJECT') })
        }
        else if (currentBlock.type === 'codekid_show_score') {
          commands.push({ type: 'SHOW_SCORE', value: currentBlock.getFieldValue('SCORE_VAR') })
        }
        else if (currentBlock.type === 'codekid_say') {
        commands.push({ type: 'SAY', message: currentBlock.getFieldValue('MESSAGE') })
      }
      else if (currentBlock.type === 'codekid_change_scene') {
        commands.push({ type: 'CHANGE_SCENE', scene: currentBlock.getFieldValue('SCENE') })
      }
      else if (currentBlock.type === 'codekid_print') {
        commands.push({ type: 'PRINT', message: currentBlock.getFieldValue('MESSAGE') })
      }
      else if (currentBlock.type === 'codekid_set_variable') {
        commands.push({ type: 'SET_VARIABLE', variable: currentBlock.getFieldValue('VAR'), value: Number(currentBlock.getFieldValue('VAL')) })
      }
      else if (currentBlock.type === 'codekid_increment') {
        commands.push({ type: 'INCREMENT', variable: currentBlock.getFieldValue('VAR') })
      }

      currentBlock = currentBlock.getNextBlock()
    }

    return commands
  }
}
