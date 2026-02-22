def search(query: str):
    """
    Omnisearch integration with conversational, easy-to-understand responses.
    Provides information in a friendly, ChatGPT-like style that everyone can understand.
    """
    # Knowledge base with conversational, natural language responses
    knowledge_base = {
        "machine learning": """Machine Learning is basically when computers learn from examples instead of being told exactly what to do. Think of it like teaching a child to recognize animals - you show them pictures of dogs, cats, and birds, and over time they learn the patterns and can recognize new animals on their own.

This technology powers things like Netflix recommendations (suggesting shows you might like), spam filters in email, and even voice assistants like Siri. Instead of a programmer writing every single rule, the computer figures out the rules by looking at lots of examples.""",
        
        "python programming": """Python is a programming language that's super easy to learn and read. It looks almost like English, which makes it perfect for beginners. Imagine it's like giving instructions to a computer in a language that's as simple as possible.

People use Python for almost everything - building websites, analyzing data, automating repetitive tasks, and even building AI systems. It's one of the most popular programming languages in the world because it's so versatile and beginner-friendly.""",
        
        "artificial intelligence": """AI (Artificial Intelligence) is when machines can do tasks that usually need human intelligence. It's like giving computers the ability to think, learn, and make decisions.

Think about things like ChatGPT (which answers your questions), self-driving cars (that navigate on their own), or Netflix's recommendation system (that suggests movies). All of these use AI. The basic idea is: instead of manually programming everything, we let computers learn patterns from data.""",
        
        "web development": """Web Development is the art of building websites and web apps that you use every day - like Facebook, Gmail, or Amazon. It has three main parts:

1. **Frontend** - What you see and interact with (buttons, colors, animations)
2. **Backend** - The invisible part that stores data and runs the logic (like a kitchen in a restaurant)
3. **Database** - Where all your information gets saved

Think of it like building a house: Frontend is the decorations and furniture, Backend is the plumbing and electricity, and Database is the storage closet.""",
        
        "data science": """Data Science is all about finding hidden insights in large amounts of data. Imagine you have millions of customer records - Data Scientists use math, programming, and statistics to answer questions like: "What products do customers actually want?" or "Which customers are likely to leave?"

It's like being a detective for data. You collect clues (data), organize them, analyze them, and then tell a story about what you found. Companies use this to make better decisions.""",
        
        "cloud computing": """Cloud Computing means storing your files and running your programs on the internet instead of your personal computer. Instead of buying expensive servers and maintaining them yourself, you rent computing power from companies like Amazon, Google, or Microsoft.

It's like the difference between owning a car versus using an Uber. You get what you need, when you need it, without the hassle of ownership. Benefits include saving money, scaling easily, and accessing your stuff from anywhere.""",
        
        "blockchain": """Blockchain is like a digital ledger that everyone can see, but nobody can cheat. Imagine a notebook that records transactions, and instead of one person keeping it, thousands of computers have identical copies. If someone tries to change one copy, everyone else can see the cheating.

It's the technology behind Bitcoin and cryptocurrency, but it can also be used for tracking products, verifying documents, and much more. The key idea: transparency and security through decentralization.""",
        
        "cybersecurity": """Cybersecurity is basically protecting your computers, phones, and data from hackers and digital attacks. Just like you lock your house to keep burglars out, cybersecurity is about locking down your digital stuff.

This includes using strong passwords, keeping software updated, being careful about suspicious emails (phishing), and using firewalls. Hackers try to steal money, personal information, or shut down systems. Good security practices help prevent that.""",
        
        "quantum computing": """Quantum Computing is the next level up from regular computers. Regular computers use bits (0 or 1), but quantum computers use qubits that can be 0, 1, or BOTH at the same time! This means they can solve certain problems exponentially faster.

Think of it like searching for something: A regular computer checks one option at a time. A quantum computer checks many possibilities simultaneously. For some problems like drug discovery or breaking encryption, this is a game-changer.""",
        
        "iot devices": """IoT (Internet of Things) is about connecting everyday objects to the internet so they can talk to each other and to you. Your smartphone is one, but think bigger: smart refrigerators, fitness watches, doorbell cameras, and even entire homes.

These devices collect data and send it to the cloud, so you can control and monitor things from anywhere. For example, you can turn off your lights from your phone, or your fridge can tell you when you're out of milk. It's making our lives more connected and convenient.""",
    }
    
    # Convert query to lowercase for matching
    query_lower = query.lower()
    
    # Try to find a matching response
    for key, value in knowledge_base.items():
        if key in query_lower or query_lower in key:
            return value
    
    # Default response for unknown queries
    return f"Great question about '{query}'! This is an interesting topic. To get the best answer, I'd recommend searching for more specific details or consulting specialized resources. Feel free to ask about other topics like Machine Learning, Python Programming, AI, Web Development, Data Science, Cloud Computing, Blockchain, Cybersecurity, Quantum Computing, or IoT Devices - I have detailed explanations for those!"