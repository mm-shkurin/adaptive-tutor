# Story 9 — UI Tests

### 1.1 Progress shows graph edges and weak medium — Tier 1

Given progress body with topics at 35% and 52%  
When the progress screen renders  
Then a knowledge-graph region shows decorative edges  
And the weak list includes both topics  
And the weak counter matches the list length  
And the legend has no «опора» band

### 1.2 Lead mentions chat and quizzes — Tier 1

Given the progress page ready state  
Then the lead text says answers from chat and quizzes feed the topic map

### 1.3 Empty progress copy — Tier 1

Given a signed-in person with no topics  
When the progress screen renders  
Then empty topic and weak copy are shown  
And the legend has no «опора» band

### 1.4 Graph node opens topic actions — Tier 1

Given a finished topic on Progress  
When the person clicks the SVG graph node  
Then topic detail actions appear

### 1.5 Material chip scopes topics — Tier 1

Given topics on two materials  
When the person picks one material chip  
Then only that material's topics remain visible

### 1.6 Load states — Tier 1

Given progress fetch outcomes  
Then status maps to loading / ready / error / expired (aborted ignored)
