import sys

import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.layers import Dense, Embedding, LSTM


training_text = (
    "Technology changes how people communicate, learn, and solve problems. "
    "Artificial intelligence can analyze data and help people make informed decisions. "
    "Robots assist workers with repetitive tasks, while sensors collect information "
    "from homes, hospitals, and farms. Cloud services let teams share files and "
    "work together from different places. Renewable energy systems use sunlight "
    "and wind to produce electricity with fewer emissions. Engineers test new "
    "devices carefully so they remain safe and reliable. Students can use digital "
    "tools to explore science, practice languages, and create projects. Good "
    "technology should be useful, accessible, and designed with people's needs "
    "in mind. As these tools improve, communities can find creative ways to "
    "protect the environment and improve everyday life."
)

tokenizer = Tokenizer()
tokenizer.fit_on_texts([training_text])
word_ids = tokenizer.texts_to_sequences([training_text])[0]
vocabulary_size = len(tokenizer.word_index) + 1
context_length = 3

contexts = []
targets = []
for target_index in range(1, len(word_ids)):
    earliest_context_index = max(0, target_index - context_length)
    for context_start in range(earliest_context_index, target_index):
        contexts.append(word_ids[context_start:target_index])
        targets.append(word_ids[target_index])

training_inputs = pad_sequences(contexts, maxlen=context_length, padding="pre")
training_targets = np.array(targets)

model = Sequential(
    [
        Embedding(vocabulary_size, 32),
        LSTM(64),
        Dense(vocabulary_size, activation="softmax"),
    ]
)
model.compile(optimizer="adam", loss="sparse_categorical_crossentropy")
model.fit(training_inputs, training_targets, epochs=100, batch_size=32, verbose=0)

seed_text = " ".join(sys.argv[1:]).lower() if len(sys.argv) > 1 else "technology"
seed_ids = tokenizer.texts_to_sequences([seed_text])[0]
if not seed_ids:
    raise ValueError("The seed must contain at least one word from the training text.")

id_to_word = {index: word for word, index in tokenizer.word_index.items()}


def generate_line(seed, word_count):
    generated_ids = list(seed)
    for _ in range(word_count):
        model_input = pad_sequences(
            [generated_ids[-context_length:]],
            maxlen=context_length,
            padding="pre",
        )
        probabilities = model.predict(model_input, verbose=0)[0]
        top_ids = np.argsort(probabilities)[-5:]
        top_probabilities = probabilities[top_ids]
        top_probabilities = top_probabilities / top_probabilities.sum()
        next_id = int(np.random.choice(top_ids, p=top_probabilities))
        generated_ids.append(next_id)
    return " ".join(id_to_word.get(index, "") for index in generated_ids)


print(f"Generated text from seed '{seed_text}':")
for _ in range(3):
    print(generate_line(seed_ids, 12))
