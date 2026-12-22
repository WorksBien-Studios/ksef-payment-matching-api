// Node.js 22+. Only --send makes a billable request.
import { readFileSync } from "node:fs";

const host = "match-ksef-group-payments.p.rapidapi.com";
const args = process.argv.slice(2);
if (!args.length) {
  console.error("Saved example only. Use --send to call RapidAPI.");
  process.stdout.write(readFileSync(new URL("./response.json", import.meta.url)));
} else if (args.length !== 1 || args[0] !== "--send") {
  console.error("Usage: node client.mjs [--send]");
  process.exitCode = 2;
} else {
  const key = process.env.RAPIDAPI_KEY?.trim();
  if (!key) {
    console.error("Set RAPIDAPI_KEY in your server environment.");
    process.exit(2);
  }
  const payload = JSON.parse(readFileSync(new URL("./request.json", import.meta.url), "utf8"));
  try {
    const response = await fetch(`https://${host}/`, {
      method: "POST",
      redirect: "error",
      signal: AbortSignal.timeout(30000),
      headers: {
        "Content-Type": "application/json",
        "X-RapidAPI-Host": host,
        "X-RapidAPI-Key": key
      },
      body: JSON.stringify(payload)
    });
    if (!response.ok) {
      console.error(`RapidAPI returned HTTP ${response.status}. Check the plan and request.`);
      process.exitCode = 1;
    } else {
      const result = await response.json();
      if (result?.errors?.length || !result?.data?.checkGroupReceipt) {
        console.error("GraphQL did not return a complete result. Check the schema and variables.");
        process.exitCode = 1;
      } else {
        console.log(JSON.stringify(result.data.checkGroupReceipt, null, 2));
      }
    }
  } catch {
    console.error("No usable response. Check connectivity and usage before retrying.");
    process.exitCode = 1;
  }
}
