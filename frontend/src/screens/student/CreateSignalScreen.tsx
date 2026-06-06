import { useState } from "react";
import {
  Alert,
  Button,
  ScrollView,
  Text,
  TextInput,
} from "react-native";

import { createSignal } from "../../api/signals.api";

export default function CreateSignalScreen() {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [category, setCategory] = useState("");
  const [locationName, setLocationName] = useState("");

  const [loading, setLoading] = useState(false);

  async function handleSubmit() {
    try {
      setLoading(true);

      const signal = await createSignal({
        title,
        description,
        category,
        location_name: locationName,
      });

      Alert.alert(
        "Success",
        `Signal #${signal.id} created successfully`
      );

      setTitle("");
      setDescription("");
      setCategory("");
      setLocationName("");
    } catch (error: any) {
      console.log(error?.response?.data);

      Alert.alert(
        "Error",
        JSON.stringify(
          error?.response?.data || error.message
        )
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <ScrollView
      contentContainerStyle={{
        padding: 24,
        gap: 16,
      }}
    >
      <Text
        style={{
          fontSize: 28,
          fontWeight: "700",
        }}
      >
        Create Signal
      </Text>

      <TextInput
        placeholder="Title"
        value={title}
        onChangeText={setTitle}
        style={{
          borderWidth: 1,
          padding: 12,
          borderRadius: 8,
        }}
      />

      <TextInput
        placeholder="Description"
        value={description}
        onChangeText={setDescription}
        multiline
        style={{
          borderWidth: 1,
          padding: 12,
          borderRadius: 8,
          minHeight: 120,
        }}
      />

      <TextInput
        placeholder="Category"
        value={category}
        onChangeText={setCategory}
        style={{
          borderWidth: 1,
          padding: 12,
          borderRadius: 8,
        }}
      />

      <TextInput
        placeholder="Location Name"
        value={locationName}
        onChangeText={setLocationName}
        style={{
          borderWidth: 1,
          padding: 12,
          borderRadius: 8,
        }}
      />

      <Button
        title={
          loading
            ? "Creating..."
            : "Submit Signal"
        }
        onPress={handleSubmit}
        disabled={loading}
      />
    </ScrollView>
  );
}