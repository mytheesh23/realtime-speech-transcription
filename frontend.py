
import streamlit as st
import requests

st.title("Real-Time Speech Transcription")

st.write("Upload your audio file to convert speech into text.")

audio_file = st.file_uploader(
    "Choose an audio file",
    type=["wav", "mp3", "m4a"]
)

if audio_file is not None:

    st.audio(audio_file)

    if st.button("Transcribe Audio"):

        files = {
            "file": (
                audio_file.name,
                audio_file.getvalue(),
                audio_file.type
            )
        }

        response = requests.post(
            "http://127.0.0.1:8000/upload-audio",
            files=files
        )

        if response.status_code == 200:
            result = response.json()

            st.success("Transcription Successful!")

            st.write("Language:", result["language"])

            st.text_area(
                "Transcribed Text",
                result["transcribed_text"]
            )

        else:
            st.error("Transcription Failed")

# TRANSCRIPTION HISTORY

st.divider()

st.header("Transcription History")

if st.button("Load History"):
    st.session_state["show_history"] = True
if st.session_state.get("show_history", False):
    response = requests.get(
        "http://127.0.0.1:8000/transcriptions"
    )

    if response.status_code == 200:

        history = response.json()

        if history:

            for item in history:

                st.subheader(f"Transcription ID: {item['id']}")

                st.write("Language:", item["language"])

                st.text_area(
                    "Transcribed Text",
                    item["transcribed_text"],
                    key=f"history_{item['id']}"
                )
                if st.button("Edit", key=f"edit_{item['id']}"):

                    st.session_state[f"edit_mode_{item['id']}"] = True
                if st.session_state.get(f"edit_mode_{item['id']}", False):
                    updated_text = st.text_area(
                        "Edit Transcribed Text",
                        value=item["transcribed_text"],
                        key=f"updated_{item['id']}"
                    )
                    if st.button("Update", key=f"update_{item['id']}"):
                        update_response = requests.put(
                            f"http://127.0.0.1:8000/transcriptions/{item['id']}",
                            json={
                                "language": item["language"],
                                "transcribed_text": updated_text
                            }
                        )
                        if update_response.status_code == 200:
                            st.success("Transcription updated successfully!")
                            st.session_state[f"edit_mode_{item['id']}"] = False
                            st.rerun()
                        else:
                            st.error(
                                f"Error: {update_response.status_code} - {update_response.text}"
                            )
                if st.button("Delete", key=f"delete_{item['id']}"):

                    delete_response = requests.delete(
                        f"http://127.0.0.1:8000/transcriptions/{item['id']}"
                    )

                    if delete_response.status_code == 200:
                        st.success("Transcription deleted successfully!")
                        st.rerun()

                    else:
                        st.error("Unable to delete transcription.")
                st.divider()

        else:
            st.info("No transcription history found.")

    else:
        st.error("Unable to fetch history.")