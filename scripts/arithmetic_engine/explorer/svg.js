const namespace = "http://www.w3.org/2000/svg";
const tags = new Set("svg g line path rect circle ellipse polygon polyline text title desc defs pattern clipPath marker".split(" "));
const numbers = new Set("x y x1 x2 y1 y2 cx cy r rx ry width height stroke-width opacity".split(" "));
const token = /^[A-Za-z0-9_ -]+$/;
const geometry = /^[\d.,eE+\-\sMLHVZCQASTmlhvzcqast]+$/;

export function svg(tag, attrs = {}, children = []) {
  if (!tags.has(tag)) throw new TypeError("Unsupported SVG element");
  const result = document.createElementNS(namespace, tag);
  for (const [key, value] of Object.entries(attrs)) {
    let allowed = false;
    if (numbers.has(key)) allowed = typeof value === "number" && Number.isFinite(value);
    else if (["viewBox", "d", "points", "stroke-dasharray"].includes(key)) allowed = geometry.test(value);
    else if (["role", "class", "id", "text-anchor", "dominant-baseline"].includes(key)) allowed = token.test(value);
    else if (key === "tabindex") allowed = value === 0 || value === -1;
    else if (/^(?:aria|data)-[a-z-]+$/.test(key)) allowed = typeof value === "string";
    if (!allowed) throw new TypeError("Unsupported SVG attribute or value");
    result.setAttribute(key, value);
  }
  for (const child of [children].flat(Infinity)) {
    if (child instanceof SVGElement && tags.has(child.localName)) result.append(child);
    else if (typeof child === "string") result.append(document.createTextNode(child));
    else throw new TypeError("Unsupported SVG content");
  }
  return result;
}
