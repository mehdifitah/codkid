import { TextParser } from "./src/coding-engine/TextParser.js";
import { ExecutionEngine } from "./src/coding-engine/ExecutionEngine.js";

// We have to compile the TS code to JS first to test it in pure Node.
// So let's write a shell script to do exactly that, but wait, we have Vite!
