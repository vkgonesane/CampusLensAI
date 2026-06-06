import { useState } from "react";
import {
  Alert,
  Button,
  KeyboardAvoidingView,
  Platform,
  Text,
  TextInput,
  View,
} from "react-native";
import { useAuth } from "../../hooks/useAuth";

export default function LoginScreen() {
  const { login } = useAuth();

  const [email, setEmail] = useState("admin@example.com");
  const [password, setPassword] = useState("password");
  const [isSubmitting, setIsSubmitting] = useState(false);

  async function handleLogin() {
    try {
      setIsSubmitting(true);

      await login({
        email,
        password,
      });

      Alert.alert("Success", "Login successful");
    } catch (error: any) {
      console.log("========== LOGIN ERROR ==========");
      console.log(error);
      console.log(error?.response);
      console.log(error?.response?.data);
      console.log("================================");

      Alert.alert(
        "Login Failed",
        JSON.stringify(
          error?.response?.data ||
            error?.message ||
            "Unknown error occurred",
          null,
          2
        )
      );
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <KeyboardAvoidingView
      style={{
        flex: 1,
        justifyContent: "center",
        padding: 24,
        backgroundColor: "#F8FAFC",
      }}
      behavior={Platform.OS === "ios" ? "padding" : undefined}
    >
      <Text
        style={{
          fontSize: 32,
          fontWeight: "700",
          marginBottom: 8,
        }}
      >
        CampusLensAI
      </Text>

      <Text
        style={{
          fontSize: 16,
          color: "#64748B",
          marginBottom: 32,
        }}
      >
        Login to report and track campus issues.
      </Text>

      <View style={{ gap: 12 }}>
        <TextInput
          value={email}
          onChangeText={setEmail}
          placeholder="Email"
          autoCapitalize="none"
          keyboardType="email-address"
          style={{
            borderWidth: 1,
            borderColor: "#CBD5E1",
            borderRadius: 12,
            padding: 14,
            backgroundColor: "white",
          }}
        />

        <TextInput
          value={password}
          onChangeText={setPassword}
          placeholder="Password"
          secureTextEntry
          style={{
            borderWidth: 1,
            borderColor: "#CBD5E1",
            borderRadius: 12,
            padding: 14,
            backgroundColor: "white",
          }}
        />

        <Button
          title={isSubmitting ? "Logging in..." : "Login"}
          onPress={handleLogin}
          disabled={isSubmitting}
        />
      </View>
    </KeyboardAvoidingView>
  );
}