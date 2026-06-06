import { Button, Text, View } from "react-native";
import { useAuth } from "../../hooks/useAuth";

export default function StudentHomeScreen() {
  const { user, logout } = useAuth();

  return (
    <View
      style={{
        flex: 1,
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
        CampusLensAI
      </Text>

      <Text>
        Welcome {user?.full_name || user?.email}
      </Text>

      <Text>
        Role: {user?.role}
      </Text>

      <Button
        title="Logout"
        onPress={logout}
      />
    </View>
  );
}