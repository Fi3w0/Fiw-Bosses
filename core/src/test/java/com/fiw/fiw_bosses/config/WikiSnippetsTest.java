package com.fiw.fiw_bosses.config;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import org.junit.jupiter.api.Test;

import java.io.IOException;
import java.io.StringReader;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import java.util.stream.Stream;

import static org.junit.jupiter.api.Assertions.assertTrue;

/**
 * Every boss file and ability entry shown in the wiki (docs/wiki/*.md) must pass the same
 * validator the mod uses, so the examples people copy actually load.
 */
class WikiSnippetsTest {

    private static final Pattern JSON_BLOCK = Pattern.compile("```json\\n(.*?)\\n```", Pattern.DOTALL);

    private static Path wiki() {
        Path here = Path.of("").toAbsolutePath();
        Path root = here.getFileName().toString().equals("core") ? here.getParent() : here;
        return root.resolve("docs").resolve("wiki");
    }

    @Test
    void everyWikiBossAndAbilitySnippetValidates() throws IOException {
        List<String> problems = new ArrayList<>();
        int checked = 0;
        List<Path> pages;
        try (Stream<Path> s = Files.list(wiki())) {
            pages = s.filter(p -> p.toString().endsWith(".md")).sorted().toList();
        }
        for (Path page : pages) {
            Matcher m = JSON_BLOCK.matcher(Files.readString(page));
            int n = 0;
            while (m.find()) {
                n++;
                JsonElement json = JsonParser.parseString(m.group(1));
                if (!json.isJsonObject()) continue;
                JsonObject boss = asBoss(json.getAsJsonObject());
                if (boss == null) continue;
                String name = page.getFileName() + " block " + n;
                var result = ConfigValidator.boss(name, new StringReader(boss.toString()));
                result.issues().forEach(i -> problems.add(i.describe()));
                checked++;
            }
        }
        assertTrue(checked > 100, "only " + checked + " wiki snippets checked in " + wiki());
        assertTrue(problems.isEmpty(), "\n" + String.join("\n", problems));
    }

    @Test
    void aMisspelledFieldIsCaught() {
        var result = ConfigValidator.boss("typo", new StringReader("{\"id\":\"x\",\"helth\":5,\"phases\":[{}]}"));
        assertTrue(!result.issues().isEmpty(), "the validator must report an unknown field");
    }

    /**
     * A whole boss file is checked as it is. A single ability entry is wrapped in a minimal boss
     * so its type and shape are checked. Other snippets (settings, minions, fragments) are skipped.
     */
    private static JsonObject asBoss(JsonObject o) {
        if (o.has("id") && o.has("phases")) return o;
        if (o.has("type") && o.get("type").isJsonPrimitive()
                && AbilityTypes.KNOWN.contains(o.get("type").getAsString())) {
            JsonObject phase = new JsonObject();
            JsonArray abilities = new JsonArray();
            abilities.add(o);
            phase.add("abilities", abilities);
            JsonArray phases = new JsonArray();
            phases.add(phase);
            JsonObject boss = new JsonObject();
            boss.addProperty("id", "wiki_snippet");
            boss.addProperty("displayName", "Wiki snippet");
            boss.add("phases", phases);
            return boss;
        }
        return null;
    }
}
