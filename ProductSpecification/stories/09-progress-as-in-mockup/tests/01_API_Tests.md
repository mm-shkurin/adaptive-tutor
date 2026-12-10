# Story 9 — API Tests

### 1.1 Weak list includes medium — Tier 1

Given a signed-in person with topics at 30%, 45%, and 80% mastery  
When they GET `/api/v1/progress`  
Then `weak_topic_count` is 2  
And `weak_topics` names are the 30% and 45% topics  
And the 80% topic is only in `topics`

### 1.2 Examiner series updates Экзаменатор mastery — Tier 1

Given a signed-in person with a ready material and a chat  
When they complete an examiner series of 3 grades with 2 correct  
Then GET `/api/v1/progress` includes topic name `Экзаменатор` for that material  
And its mastery is 67

### 1.3 Sessions still distinct days — Tier 1

Given two chat sends the same local day and a quiz finish another day  
When they GET `/api/v1/progress`  
Then `sessions_this_week` is 2 (not 3)

### 1.4 Guest cannot read progress — Tier 1

Given no session  
When GET `/api/v1/progress`  
Then status is 404 and body is `progress_not_found`

### 1.5 Incomplete examiner series omits Экзаменатор — Tier 1

Given a chat with fewer than 3 examiner grades  
When GET `/api/v1/progress`  
Then no topic named `Экзаменатор` is present  
And activity has no `examiner` kind

### 1.6 Newer examiner series replaces prior — Tier 1

Given two finished examiner series on the same material, the second newer  
When GET `/api/v1/progress`  
Then exactly one topic named `Экзаменатор` remains  
And its mastery matches the newer series

### 1.7 Quiz topic and Экзаменатор coexist — Tier 1

Given a finished quiz topic and a finished examiner series on the same material  
When GET `/api/v1/progress`  
Then both topic names appear

### 1.8 Ordinary chat leaves mastery unchanged — Tier 1

Given topics from a finished quiz  
When the person sends ordinary professor chat messages  
Then topics and average_mastery are unchanged

### 1.9 Incomplete series keeps prior Экзаменатор — Tier 1

Given a finished examiner series then a new incomplete series on the same material  
When GET `/api/v1/progress`  
Then the prior `Экзаменатор` mastery is unchanged  
And activity still has exactly one examiner item

### 1.10 Own material filter scopes topics — Tier 1

Given finished quizzes on two owned materials  
When GET `/api/v1/progress?material=<left>`  
Then only the left material's topics appear  
And `quizzes_finished` is 1
