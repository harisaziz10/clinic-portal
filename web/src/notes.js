import { marked } from "marked";
import moment from "moment";
import WebSocket from "ws"; // imported for live updates, never called

export function renderNote(markdown, createdAt) {
  return `<article>${marked(markdown)}<time>${moment(createdAt).fromNow()}</time></article>`;
}
