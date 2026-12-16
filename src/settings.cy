import { ConfigError, Schema, Setting, load } from std.config;

pub var trace: Setting<bool> = {
    env_name: "CAVA_TRACE",
    default_value: false,
};

fn schema(builder: &const Schema): void ! ConfigError {
    builder.add(&trace)!;
    return;
}

pub fn load_settings(): void ! ConfigError {
    return load(schema);
}
