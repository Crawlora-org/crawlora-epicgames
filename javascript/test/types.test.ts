import { EpicGamesClient } from "../src/index.js";

const client = new EpicGamesClient({ apiKey: "test-key" });
void client.achievements({"namespace": "sample"});
void client.request("epicgames-achievements", {"namespace": "sample"});
const streamResponse: Promise<Response> = client.request("epicgames-achievements", {"namespace": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("epicgames-achievements", {"namespace": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.achievements({"namespace": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("epicgames-achievements", {"namespace": "sample", "locale": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("epicgames-achievements", {"namespace": "sample"}, { responseType: "text" });
void rawText;


void client.bundles();
void client.request("epicgames-bundles");
// @ts-expect-error The selected operation requires its documented params.
void client.achievements();
