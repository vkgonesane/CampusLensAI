import { Button, Text, View } from "react-native";
import { NativeStackScreenProps } from "@react-navigation/native-stack";
import { StudentStackParamList } from "../../navigation/StudentNavigator";
import { useAuth } from "../../hooks/useAuth";

type Props = NativeStackScreenProps<StudentStackParamList, "StudentHome">;

export default function StudentHomeScreen({ navigation }: Props) {
  const { user, logout } = useAuth();

  return (
    <View style={{ flex: 1, padding: 24, gap: 16 }}>
      <Text style={{ fontSize: 32, fontWeight: "700" }}>
        CampusLensAI
      </Text>

      <Text>Welcome {user?.full_name || user?.email}</Text>
      <Text>Role: {user?.role}</Text>

      <Button
        title="Create Signal"
        onPress={() => navigation.navigate("CreateSignal")}
      />

      <Button
        title="My Signals"
        onPress={() => navigation.navigate("SignalList")}
      />

      <Button title="Logout" onPress={logout} />
    </View>
  );
}