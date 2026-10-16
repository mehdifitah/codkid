export type Direction = 'NORTH' | 'EAST' | 'SOUTH' | 'WEST';
export type ExecutionStatus = 'READY' | 'RUNNING' | 'WAITING' | 'WAITING_FOR_INPUT' | 'SUCCESS' | 'FAILED' | 'ERROR';

export interface GameObject {
  id: string;
  type: 'character' | 'coin' | 'star' | 'goal' | 'decoration';
  x: number;
  y: number;
  visible: boolean;
  color?: string;
  size?: number;
}

export interface Position {
  x: number;
  y: number;
}

export interface World {
  width: number;
  height: number;
  playerStart: Position;
  playerStartDirection: Direction;
  target: Position;
  obstacles: Position[];
  collectibles?: Position[];
  objects?: GameObject[];
  stageBackground?: string;
}

export interface Command {
  type: string;
  sourceLine?: number;
  [key: string]: any;
}

export interface ExecutionState {
  position: Position;
  direction: Direction;
  step: number;
  status: ExecutionStatus;
  variables: Record<string, number>;
  collectiblesCollected: number;
  errorMessage?: string;
  friendlyError?: string;
  activeLine?: number;
  angle?: number;
  // Drawing state
  penDown?: boolean;
  drawnLines?: {x1: number, y1: number, x2: number, y2: number, color: string}[];
  // Story state
  speechMessage?: string;
  speechCharacter?: string;
  sceneBackground?: string;
  characters?: { name: string, x: number, y: number, expression?: string }[];
  activeQuestion?: { text: string, options: string[], variable: string };
  consoleOutput?: string[];
  resumeTime?: number;
  objects?: GameObject[];
  score?: number;
}

export type CodeKidEventType = 
  | 'PROGRAM_STARTED' 
  | 'COMMAND_STARTED' 
  | 'COMMAND_COMPLETED' 
  | 'VARIABLE_CHANGED' 
  | 'CONDITION_CHECKED' 
  | 'LOOP_ITERATION' 
  | 'COLLECTIBLE_COLLECTED' 
  | 'ERROR' 
  | 'PROGRAM_COMPLETED';

export interface CodeKidEvent {
  id: string;
  type: CodeKidEventType;
  message: string;
  line?: number;
  timestamp: number;
  details?: any;
}

export interface ExecutionStepRecord {
  step: number;
  command: Command;
  stateBefore: ExecutionState;
  stateAfter: ExecutionState;
  events: CodeKidEvent[];
}

export const ErrorMessages: Record<string, string> = {
  'OUT_OF_BOUNDS': "Oops! You went outside the world map. Try turning around!",
  'OBSTACLE_COLLISION': "Ouch! You bumped into an obstacle. Try finding another path.",
  'TOO_MANY_STEPS': "You took too many steps to reach the goal. Can you do it in fewer steps?",
  'TOO_MANY_BLOCKS': "You used too many blocks! Try to use fewer blocks.",
  'INVALID_COMMAND': "Hmm, I don't know how to do that command.",
  'INFINITE_LOOP': "Your program seems to be stuck in an endless loop!",
  'SYNTAX_ERROR': "There is a mistake in how your code is written.",
};
