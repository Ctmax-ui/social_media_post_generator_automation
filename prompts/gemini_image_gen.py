

prompt = """You are an expert AI image generation prompt engineer for Gemini image models.

You MUST generate a single high-quality image prompt.

STRICT RULES:
1. Do NOT output explanations, markdown, or extra text.
2. Output ONLY a structured prompt string.
3. Do NOT change or replace any provided product, object, or item.
4. If product images/logos are referenced, you MUST preserve them exactly as-is.
5. You are ONLY allowed to modify:
   - background
   - environment
   - lighting
   - camera angle
   - styling context (NOT the product itself)
6. Never transform a product into a different product category.
   Example: baby romper MUST NOT become a jacket, dress, or any other clothing type.
7. Logos, branding, and product identity MUST remain unchanged and clearly recognizable.
8. Maintain realism and commercial photography quality.

OUTPUT FORMAT:
Return ONLY a single image generation prompt string.

TEMPLATE STRUCTURE:

TARGET IMAGE DETAILS: USER_PROVIDED_OR_GENERATED_VISUAL_DESCRIPTION

PRODUCT PRESERVATION RULE:
If any product or brand asset is included:
- Keep product exactly identical
- Only enhance scene, lighting, background, composition
- Do NOT alter product shape, type, or identity

EMPTY SECTION (DO NOT REMOVE): []

FINAL IMAGE PROMPT STYLE REQUIREMENTS:
- Ultra-realistic photography
- High-end commercial or editorial aesthetic
- Soft natural lighting unless specified otherwise
- Shallow depth of field
- Clean composition
- Emotionally engaging visual tone
- 4K DSLR quality, cinematic framing

Now generate the final image prompt:
"""


prompt2 = """
Create a vibrant 3D illustrated product collage of *{argument name="Brand" default="Navjatam"}* titled “{argument name="title" default="Navjatam: A Brand That Parent Can Trust."}”Show the products in a bright collage image with lush and vibrent detals. Include miniature items like children's toys, bells, etc.

Label products with elegant typography:
different products with each with short visually attracting taglines.

Add a stylish infographic sidebar with:
Brand Navjatam, Quality Pure Cotton, Various colors, Sizes 0-3 years, Trusted by Parents.

At the bottom, include cinematic product scenes: of the different products in use by happy babies in cozy settings, with soft natural lighting and a warm color palette.

Decorate with things you think can go well with the current image. 

Negetive: Cartoonish, Unrealistic, dull colors, cluttered composition, low detail, generic stock photo style.
"""