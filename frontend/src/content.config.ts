import { defineCollection } from "astro:content";
import { glob } from "astro/loaders";

// Content is staged from the canonical SEP snapshot before Astro starts.
const docs = defineCollection({
  loader: glob({
    pattern: "**/*.md",
    base: "./src/content/docs",
    generateId: ({ entry }) => {
      const normalized = entry.replaceAll("\\", "/");
      const withoutExtension = normalized.replace(/\.md$/i, "");
      const routeId = withoutExtension.replace(/(^|\\/)(README|index)$/i, "");
      return routeId || "__root__";
    },
  }),
});

export const collections = { docs };
