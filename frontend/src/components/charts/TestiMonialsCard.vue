<template>
  <div class="card">

    <div class="card-content">

      <!-- Profile Image -->
      <div class="avatar">
        <img
          :src="defaultUser"
          alt="Resident"
        />
      </div>

      <!-- Resident Details -->
      <div class="details">

        <h3 class="name">
          {{ testimonialsCardData.resident_name }}
        </h3>

        <p class="room">
          Room {{ testimonialsCardData.room_no }}
        </p>

        <div class="stars">
          <span
            v-for="i in 5"
            :key="i"
            :class="[
              'star',
              i <= roundedRating ? 'filled' : 'empty'
            ]"
          >
            ★
          </span>
        </div>

      </div>

    </div>

  </div>
</template>

<script>
import defaultUser from "@/assets/icons/default-user-image.png"

export default {
  name: "TestiMonialsCard",

  props: {
    testimonialsCardData: {
      type: Object,
      required: true
    }
  },

  data() {
    return {
      defaultUser
    }
  },

  methods: {
    ratingValue(text) {
      const ratings = {
        Excellent: 5,
        Good: 4,
        Average: 3,
        Unsatisfactory: 2,
        Poor: 1
      }

      return ratings[text] || 0
    }
  },

  computed: {
    averageRating() {

      const ratings =
        this.testimonialsCardData?.ratings || {}

      const values =
        Object.values(ratings).map(r =>
          this.ratingValue(r)
        )

      if (!values.length) {
        return 0
      }

      const total =
        values.reduce((a, b) => a + b, 0)

      return total / values.length
    },

    // roundedRating() {
    //   return Math.round(this.averageRating)
    // }
    roundedRating() {
      return Math.floor(this.averageRating)
    }
  }
}
</script>

<style scoped>

.card {
  background: #ffffff;
  border-radius: 18px;
  border: 1px solid #e5e7eb;
  padding: 20px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.08);
  transition: all 0.3s ease;
}

.card:hover {
  transform: translateY(-3px);
}

.card-content {
  display: flex;
  align-items: center;
  gap: 20px;
}

.avatar img {
  width: 72px;
  height: 72px;
  border-radius: 50%;
  object-fit: cover;
}

.details {
  flex: 1;
}

.name {
  margin: 0;
  font-size: 24px;
  font-weight: 700;
  color: #111827;
}

.room {
  margin-top: 4px;
  margin-bottom: 8px;
  color: #64748b;
  font-size: 18px;
}

.stars {
  display: flex;
  gap: 2px;
}

.star {
  font-size: 28px;
}

.filled {
  color: #f59e0b;
}

.empty {
  color: #d1d5db;
}

</style>