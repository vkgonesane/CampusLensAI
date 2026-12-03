import { useState } from "react";
import {
  Alert,
  Button,
  Image,
  ScrollView,
  Text,
  TextInput,
  View,
} from "react-native";
import * as ImagePicker from "expo-image-picker";
import * as Location from "expo-location";

import { createSignal } from "../../api/signals.api";
import { uploadAttachment } from "../../api/attachments.api";

export default function CreateSignalScreen() {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [category, setCategory] = useState("");
  const [locationName, setLocationName] = useState("");

  const [latitude, setLatitude] = useState<number | undefined>();
  const [longitude, setLongitude] = useState<number | undefined>();

  const [imageUri, setImageUri] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  async function handlePickImage() {
    const permission = await ImagePicker.requestMediaLibraryPermissionsAsync();

    if (!permission.granted) {
      Alert.alert("Permission required", "Please allow photo access.");
      return;
    }

    const result = await ImagePicker.launchImageLibraryAsync({
      mediaTypes: ["images"],
      allowsEditing: true,
      quality: 0.8,
    });

    if (!result.canceled) {
      setImageUri(result.assets[0].uri);
    }
  }

  async function handleUseCurrentLocation() {
    const permission = await Location.requestForegroundPermissionsAsync();

    if (!permission.granted) {
      Alert.alert("Permission required", "Please allow location access.");
      return;
    }

    const currentLocation = await Location.getCurrentPositionAsync({});

    setLatitude(currentLocation.coords.latitude);
    setLongitude(currentLocation.coords.longitude);

    Alert.alert("Location captured", "GPS coordinates added to this signal.");
  }

  async function handleSubmit() {
    if (!title.trim() || !description.trim()) {
      Alert.alert("Missing fields", "Title and description are required.");
      return;
    }

    try {
      setLoading(true);

      const signal = await createSignal({
  title,
  description,
  category: category || undefined,
  location_name: locationName || undefined,
  latitude,
  longitude,
});

if (imageUri) {
  await uploadAttachment(signal.id, imageUri);
}

Alert.alert(
  "Success",
  imageUri
    ? `Signal #${signal.id} created with image`
    : `Signal #${signal.id} created`
);

      Alert.alert("Success", `Signal #${signal.id} created successfully`);

      setTitle("");
      setDescription("");
      setCategory("");
      setLocationName("");
      setLatitude(undefined);
      setLongitude(undefined);
      setImageUri(null);
    } catch (error: any) {
      console.log("========== UPLOAD ERROR ==========");
console.log(error);
console.log(error?.response);
console.log(error?.response?.data);
console.log("==================================");

      Alert.alert(
        "Error",
        JSON.stringify(error?.response?.data || error.message)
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
        backgroundColor: "#F8FAFC",
      }}
    >
      <Text style={{ fontSize: 28, fontWeight: "700" }}>Create Signal</Text>

      <TextInput
        placeholder="Title"
        value={title}
        onChangeText={setTitle}
        style={{
          borderWidth: 1,
          borderColor: "#CBD5E1",
          padding: 12,
          borderRadius: 8,
          backgroundColor: "white",
        }}
      />

      <TextInput
        placeholder="Description"
        value={description}
        onChangeText={setDescription}
        multiline
        style={{
          borderWidth: 1,
          borderColor: "#CBD5E1",
          padding: 12,
          borderRadius: 8,
          minHeight: 120,
          backgroundColor: "white",
        }}
      />

      <TextInput
        placeholder="Category"
        value={category}
        onChangeText={setCategory}
        style={{
          borderWidth: 1,
          borderColor: "#CBD5E1",
          padding: 12,
          borderRadius: 8,
          backgroundColor: "white",
        }}
      />

      <TextInput
        placeholder="Location Name"
        value={locationName}
        onChangeText={setLocationName}
        style={{
          borderWidth: 1,
          borderColor: "#CBD5E1",
          padding: 12,
          borderRadius: 8,
          backgroundColor: "white",
        }}
      />

      <View style={{ gap: 8 }}>
        <Button title="Use Current Location" onPress={handleUseCurrentLocation} />

        {latitude && longitude ? (
          <Text>
            GPS: {latitude.toFixed(5)}, {longitude.toFixed(5)}
          </Text>
        ) : (
          <Text style={{ color: "#64748B" }}>No GPS location added yet.</Text>
        )}
      </View>

      <View style={{ gap: 8 }}>
        <Button title="Pick Image" onPress={handlePickImage} />

        {imageUri ? (
          <Image
            source={{ uri: imageUri }}
            style={{
              width: "100%",
              height: 220,
              borderRadius: 12,
              backgroundColor: "#E2E8F0",
            }}
            resizeMode="cover"
          />
        ) : (
          <Text style={{ color: "#64748B" }}>No image selected yet.</Text>
        )}
      </View>

      <Button
        title={loading ? "Creating..." : "Submit Signal"}
        onPress={handleSubmit}
        disabled={loading}
      />
    </ScrollView>
  );
}