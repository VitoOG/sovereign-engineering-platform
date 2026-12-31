import { defineCollection } from "astro:content";
import { glob } from "astro/loaders";

function documentLoader(base: string) {
  return glob({
    pattern: "**/*.md",
    base,
    generateId: ({ entry }) => {
      const normalized = entry.replaceAll("\\", "/");
      const withoutExtension = normalized.replace(/\.md$/i, "");
      const routeId = withoutExtension.replace(/(^|\/)(README|index)$/i, "");
      return routeId || "__root__";
    },
  });
}

// Canonical English records and reviewed Russian editions share the same IDs.
const docs = defineCollection({
  loader: documentLoader("./src/content/docs"),
});

const ruDocs = defineCollection({
  loader: documentLoader("./src/content/ru"),
});

export const collections = { docs, ruDocs };
