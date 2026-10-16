import codecs

filepath = "frontend/src/coding-engine/types.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

game_obj_str = """export interface GameObject {
  id: string;
  type: 'character' | 'coin' | 'star' | 'goal' | 'decoration';
  x: number;
  y: number;
  visible: boolean;
  color?: string;
  size?: number;
}

export interface Position {"""

content = content.replace("export interface Position {", game_obj_str)

content = content.replace("collectibles?: Position[];", "collectibles?: Position[];\n  objects?: GameObject[];\n  stageBackground?: string;")

content = content.replace("resumeTime?: number;", "resumeTime?: number;\n  objects?: GameObject[];\n  score?: number;")

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("types.ts updated for Blank Canvas")
