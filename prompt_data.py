# ─────────────────────────────────────────────
# PROMPT DATA LIBRARY
# Each entry has: keywords, tip, and 3 variations
# ─────────────────────────────────────────────

CHATGPT_PATTERNS = [

    {
        "keywords": ["email", "write email", "draft email", "send email", "reply email", "professional email", "formal email"],
        "tip": "Always tell the AI who you're writing to, what your goal is, and what tone you want. The more context, the better the email.",
        "variations": [
            {
                "label": "Professional and concise",
                "prompt": "Write a professional email to {context}. Keep it concise, clear, and respectful. Use a formal tone. Include a subject line, greeting, main message, and a polite closing. No more than 150 words."
            },
            {
                "label": "Friendly and warm",
                "prompt": "Write a friendly but professional email to {context}. Use a warm, approachable tone while still being respectful. Include a subject line and keep it conversational. Around 100-150 words."
            },
            {
                "label": "Detailed with context",
                "prompt": "Write a detailed email to {context}. Structure it with: 1) A clear subject line, 2) A polite opening, 3) The main message with all necessary details, 4) Any action items or next steps, 5) A professional closing signature."
            }
        ]
    },

    {
        "keywords": ["decline", "reject", "turn down", "say no", "refuse", "cancel"],
        "tip": "When declining something, always acknowledge the other person's effort, give a brief reason, and end on a positive note.",
        "variations": [
            {
                "label": "Polite and brief",
                "prompt": "Write a short, polite message to decline {context}. Thank them for the opportunity, briefly mention you won't be able to proceed, and wish them well. Keep it under 100 words and maintain a respectful tone."
            },
            {
                "label": "Professional with reason",
                "prompt": "Write a professional message declining {context}. Include: acknowledgment of the offer, a brief explanation for declining, appreciation for their time, and a positive closing. Tone should be warm but firm."
            },
            {
                "label": "Friendly door-open",
                "prompt": "Write a friendly message to decline {context} while keeping the relationship positive. Express genuine appreciation, give a tactful reason, and leave the door open for future opportunities. Conversational tone, 100-150 words."
            }
        ]
    },

    {
        "keywords": ["summarize", "summary", "key points", "important points", "main points", "brief", "overview", "article", "document", "text"],
        "tip": "Tell the AI how long you want the summary, what format (bullets or paragraph), and who the audience is for the best results.",
        "variations": [
            {
                "label": "Bullet point summary",
                "prompt": "Summarize the following {context} into clear bullet points. Extract only the most important information. Use simple, plain English. List no more than 7 key points. Each bullet should be one sentence."
            },
            {
                "label": "Short paragraph summary",
                "prompt": "Write a concise 3-4 sentence summary of the following {context}. Focus on the main idea, key findings, and any important conclusions. Write as if explaining to someone who hasn't read the original."
            },
            {
                "label": "Detailed structured summary",
                "prompt": "Provide a structured summary of the following {context} with these sections: 1) Main Topic (1 sentence), 2) Key Points (3-5 bullets), 3) Important Details (2-3 bullets), 4) Conclusion or Takeaway (1-2 sentences)."
            }
        ]
    },

    {
        "keywords": ["cover letter", "job application", "apply for job", "applying for", "job letter"],
        "tip": "A great cover letter connects your specific experience to the job requirements. Always mention the company name and role.",
        "variations": [
            {
                "label": "Classic professional",
                "prompt": "Write a professional cover letter for {context}. Structure it as: opening paragraph (why I'm applying), middle paragraph (my relevant experience and skills), closing paragraph (call to action). Keep it to one page, formal tone, no clichés."
            },
            {
                "label": "Story-driven and engaging",
                "prompt": "Write an engaging cover letter for {context} that opens with a compelling story or achievement instead of 'I am applying for...'. Highlight 2-3 specific accomplishments with measurable results. End with enthusiasm and a clear next step."
            },
            {
                "label": "Short and punchy",
                "prompt": "Write a concise cover letter for {context}. Maximum 3 short paragraphs: 1) Who I am and what I bring, 2) One specific achievement that proves my value, 3) Why this company and role excites me. Direct, confident, no fluff."
            }
        ]
    },

    {
        "keywords": ["resume", "cv", "work experience", "job description", "linkedin"],
        "tip": "Use strong action verbs and include numbers wherever possible (e.g. 'increased sales by 30%') to make your resume stand out.",
        "variations": [
            {
                "label": "Rewrite with impact",
                "prompt": "Rewrite this resume bullet point for {context} to make it more impactful. Use a strong action verb, include a quantifiable result if possible, and keep it under 20 words. Make it ATS-friendly."
            },
            {
                "label": "Full section rewrite",
                "prompt": "Rewrite the work experience section for {context}. For each role: start with a powerful action verb, describe the task and responsibility, end with a measurable outcome or impact. Use past tense, no personal pronouns, ATS-optimized language."
            },
            {
                "label": "Tailor to job description",
                "prompt": "Tailor my resume for {context}. Identify the top 5 keywords from the job description and naturally incorporate them. Rewrite bullet points to mirror the language of the job posting while keeping all facts accurate."
            }
        ]
    },

    {
        "keywords": ["essay", "write essay", "academic", "assignment", "thesis", "argument", "opinion"],
        "tip": "Give the AI a clear topic, your stance or argument, the target length, and the academic level for the best essay output.",
        "variations": [
            {
                "label": "Structured academic essay",
                "prompt": "Write a well-structured academic essay on {context}. Include: introduction with a clear thesis statement, 3 body paragraphs each with a topic sentence and supporting evidence, and a conclusion that restates the thesis. Formal academic tone, no personal pronouns."
            },
            {
                "label": "Persuasive argument",
                "prompt": "Write a persuasive essay arguing {context}. Open with a strong hook, present 3 compelling arguments with evidence, address a counterargument and refute it, and close with a powerful call to action. Confident, assertive tone."
            },
            {
                "label": "Exploratory and balanced",
                "prompt": "Write a balanced analytical essay exploring {context}. Present multiple perspectives fairly, use evidence to support each view, and conclude with a nuanced personal stance. Academic tone, approximately 500 words."
            }
        ]
    },

    {
        "keywords": ["social media", "instagram", "caption", "post", "tweet", "facebook", "linkedin post", "content"],
        "tip": "Tell the AI the platform, your target audience, and the vibe you want (funny, inspirational, professional) for on-brand content.",
        "variations": [
            {
                "label": "Engaging and punchy",
                "prompt": "Write an engaging social media caption for {context}. Start with a hook that stops the scroll, add 2-3 sentences of value or story, end with a question or call to action. Include 5 relevant hashtags. Conversational tone."
            },
            {
                "label": "Professional and informative",
                "prompt": "Write a professional social media post about {context}. Share a key insight or tip, back it up with a brief example, and end with a thought-provoking question to drive comments. No more than 150 words. Include 3 hashtags."
            },
            {
                "label": "Storytelling style",
                "prompt": "Write a storytelling social media post about {context}. Open with a personal or relatable scenario, build to a key lesson or insight, and close with an inspiring or actionable takeaway. Warm, human tone. 150-200 words."
            }
        ]
    },

    {
        "keywords": ["translate", "translation", "language", "spanish", "french", "hindi", "arabic", "chinese", "german"],
        "tip": "Always specify the target language and whether you want a formal or casual translation for the most accurate result.",
        "variations": [
            {
                "label": "Direct translation",
                "prompt": "Translate the following text about {context} into [target language]. Keep the meaning as close to the original as possible. Use natural, fluent language that a native speaker would use."
            },
            {
                "label": "Formal translation",
                "prompt": "Provide a formal translation of {context} into [target language]. Use polite, professional language suitable for business or official documents. Preserve the original structure and formatting."
            },
            {
                "label": "Simple everyday translation",
                "prompt": "Translate {context} into simple, everyday [target language] that anyone can understand. Avoid complex vocabulary. Make it sound natural and conversational, like how a normal person would say it."
            }
        ]
    },

    {
        "keywords": ["explain", "what is", "how does", "teach me", "understand", "learn", "concept", "meaning", "define"],
        "tip": "Tell the AI your current knowledge level (beginner, intermediate, expert) so it adjusts the explanation to exactly your level.",
        "variations": [
            {
                "label": "Explain like I'm a beginner",
                "prompt": "Explain {context} in very simple terms for a complete beginner. Use everyday language, no jargon. Use a real-life analogy to make it relatable. Keep the explanation under 200 words and end with one key takeaway."
            },
            {
                "label": "Step-by-step breakdown",
                "prompt": "Break down {context} into simple steps. Number each step clearly. Start from the very basics and build up gradually. Use examples for each step. Write as if explaining to someone with no background knowledge."
            },
            {
                "label": "Detailed technical explanation",
                "prompt": "Give a thorough explanation of {context}. Cover: what it is, how it works, why it matters, common use cases, and any important nuances. Use clear headings for each section. Suitable for someone with some background knowledge."
            }
        ]
    },

    {
        "keywords": ["plan", "schedule", "organize", "routine", "strategy", "roadmap", "steps", "how to", "guide"],
        "tip": "The more specific your goal and constraints (time, resources, skill level), the more useful and realistic the plan will be.",
        "variations": [
            {
                "label": "Simple action plan",
                "prompt": "Create a simple step-by-step action plan for {context}. List the steps in order from first to last. Keep each step clear and actionable. Include a rough time estimate for each step. Suitable for a beginner."
            },
            {
                "label": "Detailed weekly plan",
                "prompt": "Create a detailed weekly plan for {context}. Break it down day by day with specific tasks, time blocks, and goals for each day. Include tips for staying on track and what to do if you fall behind."
            },
            {
                "label": "Strategic roadmap",
                "prompt": "Create a strategic roadmap for {context}. Divide it into 3 phases: Short-term (week 1-2), Medium-term (month 1), Long-term (month 2-3). For each phase list key milestones, actions, and success metrics."
            }
        ]
    },

    {
        "keywords": ["story", "write story", "fiction", "creative writing", "short story", "narrative", "character", "novel"],
        "tip": "Give the AI a genre, main character, setting, and the core conflict for a story that feels original and engaging.",
        "variations": [
            {
                "label": "Classic story structure",
                "prompt": "Write a short story about {context}. Follow the classic structure: introduction (set the scene and introduce the character), rising action (introduce a problem or conflict), climax (the most intense moment), and resolution (how it ends). 400-500 words."
            },
            {
                "label": "Vivid and descriptive",
                "prompt": "Write a vivid, descriptive short story about {context}. Focus on sensory details — what characters see, hear, feel, and smell. Use rich language and metaphors. Show emotions through actions rather than telling. 300-400 words."
            },
            {
                "label": "Dialogue-driven",
                "prompt": "Write a story about {context} told mostly through dialogue between characters. Use the conversation to reveal personality, conflict, and plot. Include brief action beats between dialogue. Keep it punchy and fast-paced. 300-400 words."
            }
        ]
    },

    {
        "keywords": ["recipe", "cook", "food", "meal", "ingredients", "dish", "bake", "cooking"],
        "tip": "Mention dietary restrictions, available ingredients, cooking skill level, and how many people you're cooking for to get the most useful recipe.",
        "variations": [
            {
                "label": "Simple beginner recipe",
                "prompt": "Give me a simple recipe for {context} suitable for a beginner cook. List all ingredients with exact measurements first. Then give numbered step-by-step instructions. Include prep time, cook time, and serving size. Keep instructions clear and simple."
            },
            {
                "label": "Quick weeknight version",
                "prompt": "Give me a quick and easy recipe for {context} that takes under 30 minutes. Focus on minimal ingredients (under 10), simple techniques, and shortcuts without sacrificing flavor. Include tips for meal prep."
            },
            {
                "label": "Restaurant quality version",
                "prompt": "Give me a restaurant-quality recipe for {context}. Include professional techniques, tips for presentation, and how to elevate the flavors. List ingredients with precise measurements and detailed step-by-step instructions. Include chef tips for each key step."
            }
        ]
    },

    {
        "keywords": ["business", "startup", "idea", "product", "pitch", "entrepreneur", "market", "company"],
        "tip": "The best business prompts include your target customer, the problem you're solving, and what makes your idea different from competitors.",
        "variations": [
            {
                "label": "Business idea evaluation",
                "prompt": "Evaluate this business idea: {context}. Analyze: target market and size, main value proposition, top 3 strengths, top 3 risks or challenges, main competitors, and a recommendation on whether to pursue it. Be honest and direct."
            },
            {
                "label": "One-page business plan",
                "prompt": "Create a one-page business plan for {context}. Include: business description (2 sentences), target customer, problem being solved, solution, revenue model, marketing strategy (top 2-3 channels), and 6-month milestones."
            },
            {
                "label": "Investor elevator pitch",
                "prompt": "Write a 60-second investor elevator pitch for {context}. Cover: the problem, the solution, target market size, business model, traction or proof, and the ask. Make it compelling, clear, and memorable. No jargon."
            }
        ]
    },

]

# ─────────────────────────────────────────────
# IMAGE GENERATION PATTERNS
# ─────────────────────────────────────────────

IMAGE_PATTERNS = [

    {
        "keywords": ["logo", "brand", "company logo", "business logo", "icon"],
        "tip": "Include the style (minimalist, vintage, modern), color palette, and the feeling you want the logo to convey for the best results.",
        "variations": [
            {
                "label": "Minimalist modern logo",
                "prompt": "Minimalist logo design for {context}, clean lines, simple geometric shapes, flat design, white background, professional, scalable vector style, modern typography, limited color palette of 2-3 colors"
            },
            {
                "label": "Vintage classic logo",
                "prompt": "Vintage-style logo for {context}, retro badge design, distressed texture, classic serif typography, warm earthy color palette, circular emblem, hand-crafted feel, 1950s americana aesthetic"
            },
            {
                "label": "Bold and colorful logo",
                "prompt": "Bold vibrant logo for {context}, dynamic shapes, gradient colors, modern sans-serif font, eye-catching design, high contrast, suitable for digital and print, energetic and youthful aesthetic"
            }
        ]
    },

    {
        "keywords": ["portrait", "person", "face", "headshot", "character", "woman", "man", "girl", "boy"],
        "tip": "Describe lighting, background, mood, and art style clearly. The more detail you give about the look and feel, the closer the result will be to your vision.",
        "variations": [
            {
                "label": "Realistic photography style",
                "prompt": "Professional portrait photograph of {context}, natural soft lighting, shallow depth of field, neutral background, DSLR camera quality, sharp focus on eyes, photorealistic, 85mm lens, golden hour lighting"
            },
            {
                "label": "Digital art illustration",
                "prompt": "Digital art portrait of {context}, detailed illustration, painterly style, vibrant colors, soft shading, concept art style, highly detailed, professional digital painting, cinematic composition"
            },
            {
                "label": "Cinematic movie still",
                "prompt": "Cinematic portrait of {context}, dramatic studio lighting, film grain, moody atmosphere, dark background with rim lighting, movie poster quality, high contrast, professional photography, ultra detailed"
            }
        ]
    },

    {
        "keywords": ["landscape", "nature", "scenery", "background", "environment", "forest", "mountain", "ocean", "city", "sunset"],
        "tip": "Mention the time of day, weather, season, and mood (peaceful, dramatic, mysterious) to get a landscape that matches your vision.",
        "variations": [
            {
                "label": "Photorealistic landscape",
                "prompt": "Stunning photorealistic landscape of {context}, golden hour lighting, dramatic sky, ultra detailed, 8K resolution, professional nature photography, wide angle shot, vivid colors, National Geographic style"
            },
            {
                "label": "Painterly artistic style",
                "prompt": "Beautiful oil painting of {context}, impressionist style, rich textures, vibrant brushstrokes, warm color palette, artistic masterpiece quality, reminiscent of Claude Monet, canvas texture visible"
            },
            {
                "label": "Fantasy epic landscape",
                "prompt": "Epic fantasy landscape of {context}, magical atmosphere, dramatic lighting, volumetric clouds, ethereal mist, ultra detailed, concept art style, cinematic composition, digital painting, otherworldly colors"
            }
        ]
    },

    {
        "keywords": ["product", "mockup", "packaging", "advertisement", "commercial"],
        "tip": "Describe the product clearly, the setting it's in, the lighting style, and whether it's for social media, print, or web for a professional result.",
        "variations": [
            {
                "label": "Clean studio product shot",
                "prompt": "Professional product photography of {context}, clean white studio background, soft box lighting, sharp focus, commercial quality, minimal shadows, e-commerce style, ultra detailed, 4K"
            },
            {
                "label": "Lifestyle in-context shot",
                "prompt": "Lifestyle product photograph of {context}, natural environment setting, warm ambient lighting, bokeh background, authentic feel, social media ready, aspirational mood, DSLR quality, golden hour"
            },
            {
                "label": "Dramatic advertising shot",
                "prompt": "High-end advertising photograph of {context}, dramatic cinematic lighting, dark moody background, premium luxury aesthetic, magazine quality, dynamic composition, ultra sharp, high contrast"
            }
        ]
    },

    {
        "keywords": ["anime", "cartoon", "illustration", "character design", "art", "drawing", "2d", "comic"],
        "tip": "Specify the art style clearly (e.g. Studio Ghibli, Marvel comics, flat illustration) and mention colors and mood for consistent results.",
        "variations": [
            {
                "label": "Anime style",
                "prompt": "Anime style illustration of {context}, detailed anime art, Studio Ghibli inspired, soft pastel colors, expressive eyes, clean linework, beautifully detailed background, 2D animation quality"
            },
            {
                "label": "Flat vector illustration",
                "prompt": "Flat vector illustration of {context}, clean minimal design, bold outlines, limited color palette, modern graphic design style, suitable for web and print, no gradients, geometric shapes"
            },
            {
                "label": "Comic book style",
                "prompt": "Comic book style illustration of {context}, bold thick outlines, halftone shading, dynamic pose and composition, vibrant primary colors, Marvel or DC comics aesthetic, action-oriented, high contrast"
            }
        ]
    },

    {
        "keywords": ["interior", "room", "design", "house", "home", "architecture", "furniture", "decor"],
        "tip": "Mention the design style (modern, Scandinavian, industrial), the room type, color palette, and lighting to get realistic interior visuals.",
        "variations": [
            {
                "label": "Modern minimalist interior",
                "prompt": "Modern minimalist interior design of {context}, clean lines, neutral color palette, natural materials, Scandinavian style, abundant natural light, uncluttered space, architectural photography quality, 4K"
            },
            {
                "label": "Luxurious high-end interior",
                "prompt": "Luxury interior design of {context}, high-end finishes, marble surfaces, gold accents, dramatic lighting, rich textures, opulent decor, editorial interior photography, architectural digest quality"
            },
            {
                "label": "Cozy warm interior",
                "prompt": "Cozy warm interior of {context}, soft warm lighting, natural wood tones, comfortable textiles, plants and greenery, hygge aesthetic, inviting atmosphere, lifestyle photography, golden hour feel"
            }
        ]
    },

]

# ─────────────────────────────────────────────
# CODING AI PATTERNS
# ─────────────────────────────────────────────

CODING_PATTERNS = [

    {
        "keywords": ["build", "create", "make", "develop", "app", "website", "web app", "application"],
        "tip": "Always specify the programming language, framework, and describe the exact features you need. The more specific, the better the code.",
        "variations": [
            {
                "label": "Clear feature-by-feature build",
                "prompt": "Build {context} using [language/framework]. Requirements: [list features one by one]. Use best practices, add comments explaining key sections, handle errors gracefully, and make the code clean and readable."
            },
            {
                "label": "Step-by-step with explanation",
                "prompt": "Help me build {context} step by step. Start with the project structure, then build each component one at a time. Explain what each part does and why. Use [language]. I'm a beginner so keep explanations simple."
            },
            {
                "label": "Production-ready version",
                "prompt": "Create a production-ready {context} using [language/framework]. Include: proper error handling, input validation, clean code structure, comments, and follow industry best practices. Structure the code so it's easy to maintain and extend."
            }
        ]
    },

    {
        "keywords": ["fix", "bug", "error", "debug", "not working", "issue", "problem", "broken"],
        "tip": "Always paste the exact error message and the relevant code. The more context you give, the faster the AI can find and fix the bug.",
        "variations": [
            {
                "label": "Find and fix the bug",
                "prompt": "Here is my code for {context}: [paste code]. I'm getting this error: [paste error message]. Find the bug, explain what's causing it in simple terms, and give me the corrected code."
            },
            {
                "label": "Debug with explanation",
                "prompt": "Debug this code for {context}: [paste code]. Error: [paste error]. Please: 1) Identify the exact line causing the issue, 2) Explain why this error happens, 3) Provide the fixed code, 4) Tell me how to avoid this mistake in the future."
            },
            {
                "label": "Full code review",
                "prompt": "Review this code for {context}: [paste code]. Check for: bugs or errors, performance issues, security vulnerabilities, code style improvements, and anything that could break. Give me a corrected and improved version."
            }
        ]
    },

    {
        "keywords": ["function", "method", "script", "automate", "automation"],
        "tip": "Describe exactly what input the function takes, what it should do with it, and what output it should return.",
        "variations": [
            {
                "label": "Simple clean function",
                "prompt": "Write a clean function in [language] for {context}. Input: [describe input]. Output: [describe output]. Add a docstring explaining what it does. Keep it simple and readable with meaningful variable names."
            },
            {
                "label": "Function with error handling",
                "prompt": "Write a robust function in [language] for {context}. Include: proper error handling with try/except, input validation, clear docstring, type hints, and meaningful error messages. Return None or raise exceptions appropriately."
            },
            {
                "label": "Optimized for performance",
                "prompt": "Write a performance-optimized function in [language] for {context}. Focus on efficiency — minimize time and space complexity. Add comments explaining the approach, include a docstring with time complexity, and show an example usage."
            }
        ]
    },

    {
        "keywords": ["sql", "database", "query", "table", "data", "mysql", "postgresql", "mongodb"],
        "tip": "Describe your table structure (column names and types) and exactly what data you want to retrieve or manipulate.",
        "variations": [
            {
                "label": "Simple readable query",
                "prompt": "Write a simple SQL query for {context}. Table structure: [describe tables and columns]. I need to [describe what data you want]. Write clean, readable SQL with proper formatting and add a comment explaining what it does."
            },
            {
                "label": "Optimized query with joins",
                "prompt": "Write an optimized SQL query for {context}. Tables: [list tables and relationships]. Requirements: [describe output needed]. Include appropriate JOINs, WHERE clauses, and indexes to consider. Explain why each part of the query is needed."
            },
            {
                "label": "Full database schema",
                "prompt": "Design a database schema for {context}. Create all necessary tables with: proper column names and data types, primary and foreign keys, indexes for performance, and constraints. Include the CREATE TABLE statements and explain the design decisions."
            }
        ]
    },

    {
        "keywords": ["api", "endpoint", "rest", "request", "fetch", "backend"],
        "tip": "Specify the framework, the HTTP method (GET, POST, etc.), what data is sent, and what the response should look like.",
        "variations": [
            {
                "label": "Basic API endpoint",
                "prompt": "Create a basic REST API endpoint for {context} using [framework]. Method: [GET/POST/PUT/DELETE]. Input: [describe request body or params]. Output: [describe response]. Include basic error handling and status codes."
            },
            {
                "label": "Secure API with validation",
                "prompt": "Build a secure API endpoint for {context} using [framework]. Include: input validation, authentication check, proper HTTP status codes, error handling, and a clear response structure. Follow REST best practices."
            },
            {
                "label": "Full CRUD API",
                "prompt": "Build a complete CRUD API for {context} using [framework]. Create endpoints for: Create (POST), Read (GET single and list), Update (PUT/PATCH), Delete (DELETE). Include proper status codes, error handling, and data validation for each endpoint."
            }
        ]
    },

]

# ─────────────────────────────────────────────
# VIDEO AI PATTERNS
# ─────────────────────────────────────────────

VIDEO_PATTERNS = [

    {
        "keywords": ["scene", "short film", "clip", "cinematic", "movie", "film"],
        "tip": "Describe the camera movement, lighting, mood, and setting in detail. Video AI responds best to specific visual and motion descriptions.",
        "variations": [
            {
                "label": "Cinematic dramatic scene",
                "prompt": "Cinematic scene of {context}, slow dolly-in camera movement, dramatic golden hour lighting, shallow depth of field, film grain, anamorphic lens flare, moody atmospheric fog, Hollywood movie quality, 24fps cinematic look"
            },
            {
                "label": "Documentary style",
                "prompt": "Documentary-style footage of {context}, handheld camera movement, natural lighting, authentic feel, slightly desaturated color grade, observational style, realistic environment, news broadcast quality"
            },
            {
                "label": "Epic action sequence",
                "prompt": "Epic action sequence of {context}, dynamic camera movement, fast cuts, dramatic music sync, high energy, slow motion at key moments, dramatic lighting, blockbuster movie quality, ultra smooth motion"
            }
        ]
    },

    {
        "keywords": ["nature", "landscape", "wildlife", "outdoor", "environment", "weather"],
        "tip": "Include the time of day, weather conditions, and camera movements like pan, tilt, or drone shots for stunning nature videos.",
        "variations": [
            {
                "label": "Aerial drone footage",
                "prompt": "Aerial drone footage of {context}, smooth forward-moving drone shot, golden hour lighting, vast landscape, rich colors, slow smooth movement, National Geographic quality, 4K ultra HD, cinematic color grading"
            },
            {
                "label": "Time-lapse style",
                "prompt": "Time-lapse video of {context}, fast-moving clouds, dramatic sky transition, smooth camera motion, day-to-night transition, vivid colors, tripod-stable shot, high quality nature cinematography"
            },
            {
                "label": "Intimate close-up nature",
                "prompt": "Macro close-up footage of {context}, extreme detail, soft natural lighting, shallow depth of field, slow gentle movement, peaceful ambient feel, BBC Earth quality, 4K slow motion"
            }
        ]
    },

    {
        "keywords": ["product", "advertisement", "commercial", "promo", "brand video"],
        "tip": "Describe the product clearly, the target emotion (excitement, trust, luxury), and the setting for a commercial-ready video.",
        "variations": [
            {
                "label": "Sleek product reveal",
                "prompt": "Sleek product reveal video of {context}, 360-degree rotation on clean white background, dramatic spotlight lighting, smooth slow rotation, premium feel, Apple-style commercial aesthetic, sharp focus, 4K"
            },
            {
                "label": "Lifestyle brand video",
                "prompt": "Lifestyle advertisement for {context}, real people using the product in natural settings, warm golden lighting, upbeat authentic feel, social media style, 15-second format, aspirational but relatable mood"
            },
            {
                "label": "High energy promo",
                "prompt": "High energy promotional video for {context}, fast dynamic cuts, bold typography overlays, vibrant colors, upbeat rhythm, social media optimized, energetic youthful feel, 15-30 second format"
            }
        ]
    },

    {
        "keywords": ["animation", "animated", "cartoon", "motion", "explainer", "3d"],
        "tip": "Specify the animation style (2D, 3D, stop-motion), speed of movement, and color palette for consistent animated output.",
        "variations": [
            {
                "label": "Clean 2D animation",
                "prompt": "Clean 2D animated video of {context}, flat design style, smooth motion, bold colors, simple character animation, explainer video aesthetic, professional motion graphics, 24fps"
            },
            {
                "label": "Realistic 3D animation",
                "prompt": "Photorealistic 3D animated video of {context}, ray-traced lighting, smooth camera movement, highly detailed textures, cinematic quality, Pixar-inspired style, dramatic lighting, smooth 60fps motion"
            },
            {
                "label": "Looping motion graphic",
                "prompt": "Seamlessly looping motion graphic of {context}, abstract shapes, fluid smooth movement, gradient colors, hypnotic rhythm, perfect loop, social media background video style, relaxing aesthetic"
            }
        ]
    },

]

# ─────────────────────────────────────────────
# FALLBACK PATTERNS (used when nothing matches)
# ─────────────────────────────────────────────

FALLBACK_PATTERNS = {
    "chatgpt": {
        "tip": "The key to a great AI prompt is being specific: tell the AI who you are, what you want, the format you need, and the tone you prefer.",
        "variations": [
            {
                "label": "Clear and direct",
                "prompt": "You are a helpful expert assistant. I need help with {context}. Please provide a clear, well-structured response. Use simple language and organize your answer with headers if needed."
            },
            {
                "label": "Detailed with examples",
                "prompt": "Act as an expert in the relevant field. Help me with {context}. Provide a thorough response that includes: a clear explanation, 2-3 practical examples, any important tips or warnings, and a brief summary at the end."
            },
            {
                "label": "Step-by-step breakdown",
                "prompt": "I need a step-by-step guide to help me with {context}. Break this down into numbered steps, starting from the very beginning. Keep each step simple and actionable. Add a tip or note where helpful."
            }
        ]
    },
    "image": {
        "tip": "Great image prompts describe the subject, art style, lighting, mood, and technical quality. Think of it like directing a photographer or artist.",
        "variations": [
            {
                "label": "Photorealistic style",
                "prompt": "{context}, photorealistic, professional photography, natural lighting, high resolution, ultra detailed, sharp focus, 8K quality"
            },
            {
                "label": "Artistic illustration",
                "prompt": "{context}, digital art, detailed illustration, vibrant colors, professional artwork, concept art style, beautifully composed, trending on ArtStation"
            },
            {
                "label": "Cinematic atmosphere",
                "prompt": "{context}, cinematic composition, dramatic lighting, atmospheric, moody, film quality, ultra detailed, award-winning photography"
            }
        ]
    },
    "coding": {
        "tip": "Always tell the AI the programming language, your skill level, and exactly what the code needs to do. Include example inputs and outputs if possible.",
        "variations": [
            {
                "label": "Clean beginner-friendly code",
                "prompt": "Write clean, well-commented code in [language] for {context}. I'm a beginner, so please explain what each section does. Use simple, readable variable names and add helpful comments throughout."
            },
            {
                "label": "Production-ready code",
                "prompt": "Write production-quality code in [language] for {context}. Include error handling, input validation, clear documentation, and follow best practices. The code should be maintainable and scalable."
            },
            {
                "label": "With tests and documentation",
                "prompt": "Write code in [language] for {context}. Include: the main implementation, unit tests for key functions, a docstring for each function, and a README-style comment at the top explaining how to use it."
            }
        ]
    },
    "video": {
        "tip": "Describe camera movement, lighting, mood, and visual style in detail. The more specific your visual description, the better the video output.",
        "variations": [
            {
                "label": "Cinematic quality",
                "prompt": "{context}, cinematic quality, smooth camera movement, professional lighting, dramatic atmosphere, film grain, 4K resolution, movie-quality production"
            },
            {
                "label": "Clean and modern",
                "prompt": "{context}, clean modern aesthetic, smooth motion, professional production quality, bright natural lighting, social media optimized, high energy"
            },
            {
                "label": "Atmospheric and moody",
                "prompt": "{context}, atmospheric mood, dramatic lighting, slow cinematic movement, rich color grading, emotional tone, award-winning cinematography style"
            }
        ]
    }
}
